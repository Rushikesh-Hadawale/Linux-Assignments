# Five-day forecast CLI
- Runtime: Python 3.10+ with the standard library and a working HTTPS trust store. No API key or pip install is needed.
- Configuration: WEATHER_TIMEOUT sets a per-request timeout in seconds (default 12, valid range greater than 0 through 120).
- Deploy: copy weather.py to the target host. Allow outbound HTTPS to geocoding-api.open-meteo.com and api.open-meteo.com.
- Verify: run python3 -m unittest -v, then python3 weather.py --city Pune --units metric. Check the resolved city and five local dates.
- Operations: use --units imperial for Fahrenheit. Exit 0 indicates success, 1 indicates a lookup, provider, configuration or network error, and 2 indicates invalid arguments.
- Data: Open-Meteo geocoding selects the first match. The printed city and country help identify ambiguous names. Dates use the location's timezone. Forecasts change as the provider updates its models.
- Documentation: python3 weather.py --help lists arguments. Provider documentation: https://open-meteo.com/en/docs and https://open-meteo.com/en/docs/geocoding-api. Review the provider terms before commercial deployment.
- macOS Python.org installations may require a CA bundle. On this Mac the live smoke test used SSL_CERT_FILE=/etc/ssl/cert.pem before running the CLI. TLS verification stayed enabled.
