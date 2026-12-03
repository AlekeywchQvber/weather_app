# 🌦️ FastAPI 5-Day Weather Forecast API

A lightweight, fast REST API built with **FastAPI** that fetches and formats a 5-day weather forecast from the **OpenWeatherMap API**. It automatically filters the forecast to show daily midday (`12:00:00`) weather data and returns localized German city names and weather descriptions.

---

## ✨ Features

- **⚡ Fast & Modern:** Powered by FastAPI with automatic interactive API docs.
- **📅 5-Day Midday Forecast:** Filters OpenWeather's 3-hour intervals to provide clean daily snapshots at `12:00:00`.
- **🇩🇪 German Localization:** Automatically resolves city names (e.g., `Cologne` ➔ `Köln`) and translates weather conditions and descriptions into German.
- **🌡️ Metric Units:** Returns temperatures in Celsius (`°C`), wind speed in meters per second (`m/s`), and rain probability in percent (`%`).
- **🔐 Secure Configuration:** Uses environment variables via `python-dotenv` to keep your API key safe.

---

## 🛠️ Tech Stack

- **Python 3.8+**
- **FastAPI** – Web framework
- **Uvicorn** – ASGI server
- **Requests** – HTTP client for OpenWeatherMap
- **Python-Dotenv** – Environment variable management

---

## 🚀 Getting Started

### 1. Prerequisites

You need a free API key from [OpenWeatherMap](https://openweathermap.org/api).

### 2. Installation

Clone the repository and install the required dependencies:

```bash
git clone https://github.com/AlekeywchQvber/weather_app.git
cd weather_app
pip install fastapi uvicorn requests python-dotenv
```

### 3. Environment Setup

Create a `.env` file in the root directory of the project and add your OpenWeatherMap API key:

```env
OW_API=your_openweathermap_api_key_here
```

### 4. Run the Server

Start the FastAPI development server using Uvicorn (assuming your file is named `main.py`):

```bash
uv run uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

---

## 📡 API Reference

### Get 5-Day Weather Forecast

Retrieves the 5-day midday weather forecast for a given city.

```http
GET /weather/{city}
```

#### Path Parameters

| Parameter | Type     | Description                                      |
| :-------- | :------- | :----------------------------------------------- |
| `city`    | `string` | **Required**. Name of the city (e.g., `Berlin`, `Munich`, `Cologne`). |

#### Example Request

```bash
curl http://127.0.0.1:8000/weather/Cologne
```

#### Example Response

```json
{
  "Köln": [
    {
      "date": "02.12.2026",
      "condition": {
        "type": "Bewölkt",
        "description": "Überwiegend bewölkt"
      },
      "temperature": {
        "current": 7.4,
        "max": 8.1,
        "min": 6.9,
        "feels_like": 4.8
      },
      "humidity": 81,
      "wind_speed": 4.2,
      "rain_probability": 20
    }
  ]
}
```

---

## 🌤️ Supported Weather Condition Mappings

The API maps OpenWeatherMap condition IDs to clean German categories:

| Condition ID Range | German Category | English Meaning |
| :--- | :--- | :--- |
| `200 – 232` | `Gewitter` | Thunderstorm |
| `300 – 321` | `Nieselregen` | Drizzle |
| `500 – 531` | `Regen` | Rain |
| `600 – 622` | `Schnee` | Snow |
| `701 – 771` | `Nebel` | Fog / Mist |
| `781` | `Tornado` | Tornado |
| `800` | `Klarer Himmel` | Clear Sky |
| `801 – 804` | `Bewölkt` | Cloudy |
| *Other* | `Unbekannt` | Unknown |

---

## 📖 Interactive API Documentation

Once the server is running, you can test endpoints directly in your browser using FastAPI's built-in docs:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

---

# 🐰 weather_app – Niedliche 5-Tage-Wettervorhersage

Eine verspielte Wetter-Web-App im Pastell-Design mit einem FastAPI-Backend und einem Vanilla-HTML/CSS/JS-Frontend. Zu jeder Wetterlage zeigt ein passendes Hässchen-Maskottchen das aktuelle Wetter an und gibt dir süße Kleidungstipps für den Tag.

---

## 📸 Screenshots

### Startseite (Stadtsuche)
![Startseite der weather_app](frontend/docs/screenshots/home.png)

### Wettervorhersage & Hasen-Tipps
![Wettervorhersage mit Bunny-Icons und Kleidungstipps](frontend/docs/screenshots/forecast.png)

---

## ✨ Features

- **5-Tage-Wettervorhersage:** Zeigt das heutige Wetter sowie die nächsten 4 Tage (jeweils 12:00 Uhr Mittagsprognose) über die OpenWeatherMap API an.
- **Individuelle Bunny-Icons:** Eigene Inline-SVG-Hässchen für verschiedene Wetterlagen (*Klarer Himmel*, *Bewölkt*, *Regen / Nieselregen*, *Schnee*, *Gewitter*, *Nebel / Tornado*).
- **Süße Hasen-Tipps:** Temperatur-, wind- und wetterabhängige Sprüche wie *„Brrr, ganz schön frisch! Zieh dein warmes Jäckchen heute unbedingt an.“* oder *„Vergiss deinen Regenschirm nicht – sonst werden die Öhrchen ganz nass!“*.
- **Animiertes Pastell-UI:** Sanft vorbeiziehende Wolken am oberen Bildschirmrand, ein wippendes Maskottchen auf der Suchleiste und abgerundete Glaskarten.
- **Direkte Schnellsuche:** Stadt auf der Startseite eingeben oder direkt in der Vorhersage-Ansicht wechseln.

---

## 🗂️ Projektstruktur

```text
weather_app/
├── backend/
│   ├── main.py              # FastAPI-Server & OpenWeatherMap-Anbindung
│   └── .env                 # API-Key (nicht im Repository enthalten)
├── frontend/
│   ├── index.html           # Startseite mit Stadtsuche
│   ├── style.css            # Styling & Wolken-Animationen (Startseite)
│   ├── forecast.html        # 5-Tage-Vorhersage, Bunny-SVGs & API-Abfrage
│   └── forecast.css         # Styling der Vorhersage-Karten & Hasen-Tipps
├── docs/
│   └── screenshots/         # Screenshots für die README
│       ├── home.png
│       └── forecast.png
├── .gitignore
└── README.md

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
