"""Show five days of local minimum and maximum temperatures using Open-Meteo."""
import argparse
import json
import math
import os
import sys
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen

GEO = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST = "https://api.open-meteo.com/v1/forecast"

def fetch_json(endpoint, parameters):
    """Fetch a JSON object with a bounded timeout."""
    timeout = float(os.environ.get("WEATHER_TIMEOUT", "12"))
    if not math.isfinite(timeout) or not 0 < timeout <= 120:
        raise ValueError("WEATHER_TIMEOUT must be between 0 and 120 seconds (exclusive of 0)")
    with urlopen(endpoint + "?" + urlencode(parameters), timeout=timeout) as response:
        return json.load(response)

def forecast(city, units, fetch=fetch_json):
    """Resolve the first city match and retrieve its five daily temperature ranges."""
    matches = fetch(GEO, {"name": city, "count": 1}).get("results", [])
    if not matches:
        raise ValueError(f"No matching city for {city!r}")
    place = matches[0]
    unit = {"metric": "celsius", "imperial": "fahrenheit"}[units]
    result = fetch(FORECAST, {"latitude": place["latitude"], "longitude": place["longitude"],
        "daily": "temperature_2m_max,temperature_2m_min", "temperature_unit": unit,
        "timezone": "auto", "forecast_days": 5})
    daily = result["daily"]
    columns = [daily[key] for key in ("time", "temperature_2m_min", "temperature_2m_max")]
    if any(len(column) != 5 for column in columns):
        raise ValueError("The provider returned an incomplete five-day forecast")
    rows = list(zip(*columns))
    for _, low, high in rows:
        if not all(isinstance(v, (int, float)) and math.isfinite(v) for v in (low, high)):
            raise ValueError("Missing or invalid temperature")
    return place["name"], place.get("country", ""), result["daily_units"]["temperature_2m_max"], rows

def main(argv=None):
    """Return a process exit code suitable for shell automation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--city", required=True)
    parser.add_argument("--units", choices=["metric", "imperial"], default="metric")
    args = parser.parse_args(argv)
    try:
        city, country, unit, rows = forecast(args.city, args.units)
    except (URLError, OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Forecast unavailable: {error}", file=sys.stderr)
        return 1
    print(f"{city}, {country} | Five-day forecast | Open-Meteo")
    print(f"{'Local date':12} {'Low':>8} {'High':>8}  ({unit})")
    for day, low, high in rows:
        print(f"{day:12} {low:8.1f} {high:8.1f}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
