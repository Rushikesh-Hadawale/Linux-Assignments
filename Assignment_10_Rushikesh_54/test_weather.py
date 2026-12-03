"""Offline tests for city lookup, unit selection and provider failures."""
import unittest
from unittest.mock import Mock, patch
from urllib.error import URLError
from weather import forecast, main

def responses():
    return [{"results": [{"name": "Pune", "latitude": 18.5, "longitude": 73.8}]},
            {"daily": {"time": [f"2026-12-0{i}" for i in range(1, 6)],
                       "temperature_2m_min": [12] * 5, "temperature_2m_max": [24] * 5},
             "daily_units": {"temperature_2m_max": "°C"}}]

class ForecastTests(unittest.TestCase):
    def test_five_days(self):
        result = forecast("Pune", "metric", Mock(side_effect=responses()))
        self.assertEqual(len(result[3]), 5)
        self.assertEqual(result[3][0], ("2026-12-01", 12, 24))

    def test_imperial_request(self):
        fetch = Mock(side_effect=responses())
        forecast("Pune", "imperial", fetch)
        self.assertEqual(fetch.call_args.args[1]["temperature_unit"], "fahrenheit")

    def test_unknown_city(self):
        with self.assertRaisesRegex(ValueError, "No matching city"):
            forecast("Unknown", "metric", Mock(return_value={}))

    def test_partial_response(self):
        data = responses()
        data[1]["daily"]["time"].pop()
        with self.assertRaisesRegex(ValueError, "incomplete"):
            forecast("Pune", "metric", Mock(side_effect=data))

    def test_network_error(self):
        with patch("weather.forecast", side_effect=URLError("offline")):
            self.assertEqual(main(["--city", "Pune"]), 1)

if __name__ == "__main__":
    unittest.main()
