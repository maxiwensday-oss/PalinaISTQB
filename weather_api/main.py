from fastapi import FastAPI, HTTPException
from models import WeatherByCoordinates, WeatherByCity
from services import get_weather_by_coordinates, get_weather_by_city
import logging
import requests

# Logging konfigurieren: Konsole + Datei
logger = logging.getLogger("weather_api")
logger.setLevel(logging.INFO)

# Format für die Log-Ausgabe
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

# Konsole
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

# Datei
file_handler = logging.FileHandler("weather_api.log")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

app = FastAPI(
    title="Wetter API",
    description="FastAPI-Anwendung zur Abfrage von Wetterdaten über OpenWeatherMap",
    version="1.0.0"
)

@app.get("/")
def root():
    """
    Root-Endpunkt: gibt grundlegende API-Informationen zurück
    """
    return {"message": "Willkommen bei der Wetter-API", "status": "running"}

@app.post("/weather/coordinates")
def weather_by_coordinates(data: WeatherByCoordinates):
    """
    Wetterdaten anhand von Breiten- und Längengrad abrufen
    """
    logger.info(f"Anfrage für Wetterdaten: lat={data.lat}, lon={data.lon}")
    try:
        weather = get_weather_by_coordinates(data.lat, data.lon)
        logger.info("Wetterdaten erfolgreich abgerufen (Koordinaten)")
        return weather
    except requests.HTTPError as e:
        logger.error(f"Fehler beim Abrufen der Wetterdaten (Koordinaten): {e}")
        raise HTTPException(status_code=e.response.status_code, detail=e.response.text)

@app.post("/weather/city")
def weather_by_city(data: WeatherByCity):
    weather = get_weather_by_city(data.city)
    return weather