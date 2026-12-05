
import argparse
import logging
import time
from datetime import datetime, timezone

import pandas as pd
import requests

from producer.config import (
    API_URL,
    CITIES,
    POLLING_INTERVAL,
    WEATHER_VARIABLES,
)


# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger(__name__)


def fetch_weather(city):
    """Retrieve current weather data for one city."""

    params = {
        "latitude": city["latitude"],
        "longitude": city["longitude"],
        "current": ",".join(WEATHER_VARIABLES),
        "timezone": "UTC",
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=15,
        )

        response.raise_for_status()

        data = response.json()
        current = data["current"]

        record = {
            "city": city["city"],
            "country": city["country"],
            "latitude": city["latitude"],
            "longitude": city["longitude"],
            "observation_time": current["time"],
            "collected_at_utc": datetime.now(timezone.utc).isoformat(),
            "temperature_c": current["temperature_2m"],
            "humidity_percent": current["relative_humidity_2m"],
            "feels_like_c": current["apparent_temperature"],
            "precipitation_mm": current["precipitation"],
            "weather_code": current["weather_code"],
            "wind_speed_kmh": current["wind_speed_10m"],
            "wind_direction": current["wind_direction_10m"],
            "wind_gusts_kmh": current["wind_gusts_10m"],
        }

        logger.info("Weather collected successfully: %s", city["city"])

        return record

    except requests.RequestException as error:
        logger.error(
            "API request failed for %s: %s",
            city["city"],
            error,
        )

    except (KeyError, TypeError, ValueError) as error:
        logger.error(
            "Invalid weather response for %s: %s",
            city["city"],
            error,
        )

    return None


def collect_weather():
    """Collect weather data for all configured cities."""

    records = []

    for city in CITIES:
        record = fetch_weather(city)

        if record is not None:
            records.append(record)

    if not records:
        logger.warning("No weather records collected.")
        return pd.DataFrame()

    return pd.DataFrame(records)


def main():
    parser = argparse.ArgumentParser(
        description="Weather Intelligence Pipeline Producer"
    )

    parser.add_argument(
        "--once",
        action="store_true",
        help="Collect weather data once and exit.",
    )

    args = parser.parse_args()

    logger.info("Starting Weather Intelligence Producer")

    while True:
        logger.info("Beginning weather collection")

        weather_df = collect_weather()

        if not weather_df.empty:
            print("\nCollected Weather Data:")
            print(weather_df.to_string(index=False))

            logger.info(
                "Collection completed: %d records",
                len(weather_df),
            )

        if args.once:
            break

        logger.info(
            "Next collection in %d seconds",
            POLLING_INTERVAL,
        )

        time.sleep(POLLING_INTERVAL)


if __name__ == "__main__":
    main()
