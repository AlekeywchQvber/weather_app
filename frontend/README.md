# 🐰 weather_app – Niedliche 5-Tage-Wettervorhersage

Eine verspielte Wetter-Web-App im Pastell-Design mit einem FastAPI-Backend und einem Vanilla-HTML/CSS/JS-Frontend. Zu jeder Wetterlage zeigt ein passendes Hässchen-Maskottchen das aktuelle Wetter an und gibt dir süße Kleidungstipps für den Tag.

---

## 📸 Screenshots

### Startseite (Stadtsuche)
![Startseite der weather_app](docs/screenshots/home.png)

### Wettervorhersage & Hasen-Tipps
![Wettervorhersage mit Bunny-Icons und Kleidungstipps](docs/screenshots/forecast.png)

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
