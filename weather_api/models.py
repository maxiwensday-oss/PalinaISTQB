from pydantic import BaseModel, Field

class WeatherByCoordinates(BaseModel):
    """
    Modell für die Abfrage von Wetterdaten über Breiten- und Längengrad.
    """
    lat: float = Field(..., ge=-90, le=90, description="Breitengrad")
    lon: float = Field(..., ge=-180, le=180, description="Längengrad")

class WeatherByCity(BaseModel):
    """
    Modell für die Abfrage von Wetterdaten über den Stadtnamen.
    """
    city: str = Field(..., description="Name der Stadt")