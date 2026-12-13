# Agentic Weather App for Agentic Demo

A lightweight Flask weather dashboard that uses the [Open-Meteo](https://open-meteo.com/) APIs to resolve a city name and display its current weather.

The page provides a city search, weather condition icon, temperature, humidity, wind speed, and a dynamic theme based on the reported conditions.

## Features

- Resolves city names to geographic coordinates with Open-Meteo
- Displays current temperature, humidity, wind speed, and conditions
- Supports Celsius and Fahrenheit units
- Caches API responses in memory for five minutes
- Adjusts themes based on weather and temperature
- Supports city search by pressing Enter
- Provides loading, validation, and network error feedback

## Technology

- Python 3.9 or higher
- Flask
- Requests
- Open-Meteo Geocoding and Forecast APIs
- HTML, CSS, and vanilla JavaScript

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ibnehussain/agenticweatherapp.git
cd agenticweatherapp
```

### 2. Create and activate a virtual environment

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

Open <http://127.0.0.1:5000/> in a browser.

Flask runs with debug mode enabled by `app.py`; for a production deployment, use a production WSGI server and disable debug mode.

## API

### `GET /api/weather`

Returns current weather for a resolved city.

Query parameters:

| Parameter | Required | Default | Description |
| --- | --- | --- | --- |
| `city` | Yes | - | City name to search for |
| `unit` | No | `celsius` | `celsius` or `fahrenheit`; `f` is accepted as an alias |

Example:

```bash
curl "http://127.0.0.1:5000/api/weather?city=London&unit=celsius"
```

Successful response:

```json
{
  "city": "London",
  "country": "United Kingdom",
  "temperature": 12.3,
  "humidity": 81,
  "wind_speed": 14.8,
  "description": "Overcast",
  "icon": "☁️"
}
```

Error responses:

| Status | Meaning |
| --- | --- |
| `400` | The `city` parameter is missing |
| `404` | The city could not be found |
| `502` | The upstream weather service is unavailable |

### Health and version endpoints

```text
GET /health
GET /version
```

They return service status and the application version.

## Testing

Run the test suite with:

```bash
python -m pytest
```

The tests cover the homepage, static assets, health and version endpoints, route registration, and missing-city validation.

## Project Structure

```text
agenticweatherapp/
├── app.py                     Flask app factory and entry point
├── requirements.txt           Python dependencies
├── README.md                  Project setup and API documentation
├── routes/
│   ├── __init__.py
│   └── weather_routes.py      GET /api/weather endpoint
├── services/
│   ├── __init__.py
│   ├── cache.py               In-memory TTL cache
│   ├── geocode_service.py     City-to-coordinate lookup
│   ├── weather_codes.py       WMO code descriptions and icons
│   └── weather_service.py     Forecast retrieval and normalization
├── templates/
│   └── index.html             Weather dashboard template
├── static/
│   ├── css/style.css          Responsive styles and dynamic themes
│   └── js/app.js              Search and result-rendering logic
├── tests/
│   └── test_app.py            Flask route and asset tests
└── docs/
    └── handoff.md             Project handoff notes
```

## How It Works

1. The dashboard submits the selected city to `/api/weather`.
2. The server uses Open-Meteo's Geocoding API to find matching coordinates.
3. It retrieves the latest forecast for those coordinates from the Open-Meteo Forecast API.
4. WMO weather codes are translated into readable conditions and icons.
5. The normalized response is stored in the in-memory cache for five minutes.
6. The browser displays the weather data and updates the theme to match the conditions.

This implementation does not require an API key.
