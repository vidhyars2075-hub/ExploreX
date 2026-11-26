
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import date

app = FastAPI(title="ExploreX Travel API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DESTINATIONS = [
    {
        "name": "Ooty",
        "state": "Tamil Nadu",
        "category": "Hill Station",
        "best_season": "October to June"
    },
    {
        "name": "Kodaikanal",
        "state": "Tamil Nadu",
        "category": "Hill Station",
        "best_season": "April to June"
    },
    {
        "name": "Marina Beach",
        "state": "Tamil Nadu",
        "category": "Beach",
        "best_season": "November to February"
    },
    {
        "name": "Taj Mahal",
        "state": "Uttar Pradesh",
        "category": "Heritage",
        "best_season": "October to March"
    },
    {
        "name": "Munnar",
        "state": "Kerala",
        "category": "Nature",
        "best_season": "September to March"
    },
    {
        "name": "Jaipur",
        "state": "Rajasthan",
        "category": "Heritage",
        "best_season": "October to March"
    }
]


class TripRequest(BaseModel):
    origin: str
    destination: str
    travel_date: date
    days: int = 3
    travellers: int = 2
    budget: float = 0
    interests: str = "Local attractions"
    transport: str = "Any"


@app.get("/")
def home():
    return {
        "message": "Welcome to ExploreX",
        "status": "Backend is running"
    }


@app.get("/destinations")
def get_destinations(search: str = ""):
    results = [
        place for place in DESTINATIONS
        if search.lower() in (
            place["name"] + " " + place["state"]
        ).lower()
    ]

    return {
        "count": len(results),
        "destinations": results
    }


@app.get("/destinations/{name}")
def destination_details(name: str):
    for place in DESTINATIONS:
        if place["name"].lower() == name.lower():
            return place

    return {"error": "Destination not found"}


@app.post("/itinerary")
def create_itinerary(trip: TripRequest):
    if trip.days < 1 or trip.days > 14:
        return {"error": "Choose between 1 and 14 days"}

    if trip.travellers < 1:
        return {"error": "At least one traveller is required"}

    plan = []

    activities = [
        "Explore popular local attractions",
        "Discover regional food and culture",
        "Visit scenic places and local markets"
    ]

    for day in range(1, trip.days + 1):
        plan.append({
            "day": day,
            "activities": activities[(day - 1) % 3],
            "interests": trip.interests
        })

    return {
        "origin": trip.origin,
        "destination": trip.destination,
        "travel_date": trip.travel_date,
        "travellers": trip.travellers,
        "budget": trip.budget,
        "transport": trip.transport,
        "itinerary": plan,
        "notice": "Sample itinerary. Verify opening hours and travel details."
    }
