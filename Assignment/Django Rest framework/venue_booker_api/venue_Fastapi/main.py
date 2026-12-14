from datetime import datetime, timezone
from enum import Enum

from fastapi import FastAPI, status
from pydantic import BaseModel, Field

app = FastAPI()

cities = [
    {"name": "Ahmedabad", "state": "Gujarat", "venue_count": 12},
    {"name": "Mumbai", "state": "Maharashtra", "venue_count": 25},
    {"name": "Jaipur", "state": "Rajasthan", "venue_count": 8},
    {"name": "Bengaluru", "state": "Karnataka", "venue_count": 30},
    {"name": "Pune", "state": "Maharashtra", "venue_count": 15},
    {"name": "Surat", "state": "Gujarat", "venue_count": 6},
]


@app.get("/cities")
def get_cities():
    return cities


class VenueType(str, Enum):
    HALL = "HALL"
    LAWN = "LAWN"
    TERRACE = "TERRACE"


class Venue(BaseModel):
    name: str
    city: str
    venue_type: VenueType
    capacity: int = Field(ge=10)
    price_per_day: float = Field(gt=0)
    is_outdoor: bool
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class PriceHintRequest(BaseModel):
    capacity: int
    is_outdoor: bool


venues: list[Venue] = []


@app.get("/venues", response_model=list[Venue])
def get_venues():
    return venues


@app.post("/venues", response_model=Venue, status_code=status.HTTP_201_CREATED)
def create_venue(venue: Venue):
    venues.append(venue)
    return venue


@app.post("/price-hint")
def get_price_hint(request: PriceHintRequest):
    suggested_price = request.capacity * 150
    if request.is_outdoor:
        suggested_price += 5000
    return {"suggested_price": suggested_price}
