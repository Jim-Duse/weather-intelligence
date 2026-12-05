
API_URL = "https://api.open-meteo.com/v1/forecast"

# Collect weather data every 5 minutes.
POLLING_INTERVAL = 300

CITIES = [
    {
        "city": "Charlotte",
        "country": "USA",
        "latitude": 35.2271,
        "longitude": -80.8431,
    },
    {
        "city": "Atlanta",
        "country": "USA",
        "latitude": 33.7490,
        "longitude": -84.3880,
    },
    {
        "city": "Miami",
        "country": "USA",
        "latitude": 25.7617,
        "longitude": -80.1918,
    },
    {
        "city": "Chicago",
        "country": "USA",
        "latitude": 41.8781,
        "longitude": -87.6298,
    },
    {
        "city": "New York",
        "country": "USA",
        "latitude": 40.7128,
        "longitude": -74.0060,
    },
]

WEATHER_VARIABLES = [
    "temperature_2m",
    "relative_humidity_2m",
    "apparent_temperature",
    "precipitation",
    "weather_code",
    "wind_speed_10m",
    "wind_direction_10m",
    "wind_gusts_10m",
]
