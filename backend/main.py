
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

app = FastAPI(
    title="ExploreX Travel API",
    description="Travel discovery and planning services",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------------------------
# SAMPLE TRAVEL DATA
# ------------------------------------------
# These are example records, not verified live listings.
# Add verified provider data before publishing real prices,
# contact details, ratings, or booking availability.

DESTINATIONS = [
    {
        "id": 1,
        "name": "Ooty",
        "country": "India",
        "state": "Tamil Nadu",
        "category": "Hill Station",
        "description": "A hill station known for tea gardens, lakes and mountain scenery.",
        "best_season": "October to June",
        "latitude": 11.4064,
        "longitude": 76.6932,
        "image": "photo-1596395819057-e37f55a8516c",
        "source": "Sample destination information",
        "last_checked": None
    },
    {
        "id": 2,
        "name": "Kodaikanal",
        "country": "India",
        "state": "Tamil Nadu",
        "category": "Hill Station",
        "description": "A scenic hill station with forests, lakes and walking trails.",
        "best_season": "April to June; September to October",
        "latitude": 10.2381,
        "longitude": 77.4892,
        "image": "photo-1582972236019-ea4af5ffe587",
        "source": "Sample destination information",
        "last_checked": None
    },
    {
        "id": 3,
        "name": "Marina Beach",
        "country": "India",
        "state": "Tamil Nadu",
        "category": "Beach",
        "description": "A famous Chennai beach with a long urban coastline.",
        "best_season": "November to February",
        "latitude": 13.0500,
        "longitude": 80.2824,
        "image": "photo-1507525428034-b723cf961d3e",
        "source": "Sample destination information",
        "last_checked": None
    },
    {
        "id": 4,
        "name": "Taj Mahal",
        "country": "India",
        "state": "Uttar Pradesh",
        "category": "Heritage",
        "description": "A UNESCO World Heritage Site and celebrated Mughal monument.",
        "best_season": "October to March",
        "latitude": 27.1751,
        "longitude": 78.0421,
        "image": "photo-1564507592333-c60657eea523",
        "source": "Sample destination information",
        "last_checked": None
    },
    {
        "id": 5,
        "name": "Munnar",
        "country": "India",
        "state": "Kerala",
        "category": "Nature",
        "description": "A mountain destination with tea plantations and green landscapes.",
        "best_season": "September to March",
        "latitude": 10.0889,
        "longitude": 77.0595,
        "image": "photo-1602216056096-3b40cc0c9944",
        "source": "Sample destination information",
        "last_checked": None
    },
    {
        "id": 6,
        "name": "Jaipur",
        "country": "India",
        "state": "Rajasthan",
        "category": "Heritage",
        "description": "A historic city known for forts, palaces and traditional markets.",
        "best_season": "October to March",
        "latitude": 26.9124,
        "longitude": 75.7873,
        "image": "photo-1599661046827-dacff0c0f09a",
        "source": "Sample destination information",
        "last_checked": None
    },
    {
        "id": 7,
        "name": "Goa",
        "country": "India",
        "state": "Goa",
        "category": "Beach",
        "description": "A coastal destination with beaches, heritage and local cuisine.",
        "best_season": "November to February",
        "latitude": 15.2993,
        "longitude": 74.1240,
        "image": "photo-1512343879784-a960bf40e7f2",
        "source": "Sample destination information",
        "last_checked": None
    },
    {
        "id": 8,
        "name": "Kashmir",
        "country": "India",
        "state": "Jammu and Kashmir",
        "category": "Nature",
        "description": "A Himalayan region with lakes, mountains and seasonal scenery.",
        "best_season": "March to October; winter for snow",
        "latitude": 34.0837,
        "longitude": 74.7973,
        "image": "photo-1595815771614-ade9d652a65d",
        "source": "Sample destination information",
        "last_checked": None
    },
    {
        "id": 9,
        "name": "Kyoto",
        "country": "Japan",
        "state": None,
        "category": "Heritage",
        "description": "A historic Japanese city known for temples and traditional culture.",
        "best_season": "March to May; October to November",
        "latitude": 35.0116,
        "longitude": 135.7681,
        "image": "photo-1493976040374-85c8e12f0c0e",
        "source": "Sample destination information",
        "last_checked": None
    },
    {
        "id": 10,
        "name": "Rome",
        "country": "Italy",
        "state": None,
        "category": "Heritage",
        "description": "An international destination with ancient monuments and museums.",
        "best_season": "April to June; September to October",
        "latitude": 41.9028,
        "longitude": 12.4964,
        "image": "photo-1525874684015-58379d421a52",
        "source": "Sample destination information",
        "last_checked": None
    }
]

ATTRACTIONS = [
    {
        "name": "Ooty Lake",
        "destination": "Ooty",
        "category": "Nature",
        "description": "A popular lake area for sightseeing and recreation.",
        "address": "Ooty, Tamil Nadu, India",
        "opening_hours": None,
        "weekly_holiday": None,
        "adult_entry_fee": None,
        "child_entry_fee": None,
        "visiting_duration": "1–2 hours",
        "source": None,
        "verified": False
    },
    {
        "name": "Taj Mahal",
        "destination": "Agra",
        "category": "Heritage",
        "description": "A marble mausoleum commissioned by Mughal emperor Shah Jahan.",
        "address": "Agra, Uttar Pradesh, India",
        "opening_hours": None,
        "weekly_holiday": None,
        "adult_entry_fee": None,
        "child_entry_fee": None,
        "visiting_duration": "2–3 hours",
        "source": None,
        "verified": False
    },
    {
        "name": "Marina Beach",
        "destination": "Chennai",
        "category": "Beach",
        "description": "A well-known urban beach along the Bay of Bengal.",
        "address": "Chennai, Tamil Nadu, India",
        "opening_hours": None,
        "weekly_holiday": None,
        "adult_entry_fee": None,
        "child_entry_fee": None,
        "visiting_duration": "1–2 hours",
        "source": None,
        "verified": False
    }
]

HOTELS = [
    {
        "name": "Hotels in Ooty",
        "destination": "Ooty",
        "category": "Accommodation",
        "budget_category": "Budget to luxury",
        "facilities": [],
        "room_categories": [],
        "approximate_price": None,
        "rating": None,
        "address": None,
        "phone": None,
        "official_website": None,
        "booking_url": None,
        "verified": False
    },
    {
        "name": "Hotels in Chennai",
        "destination": "Chennai",
        "category": "Accommodation",
        "budget_category": "Budget to luxury",
        "facilities": [],
        "room_categories": [],
        "approximate_price": None,
        "rating": None,
        "address": None,
        "phone": None,
        "official_website": None,
        "booking_url": None,
        "verified": False
    }
]

RESTAURANTS = [
    {
        "name": "Tamil Nadu Local Food",
        "destination": "Tamil Nadu",
        "cuisine": "Tamil",
        "dishes": ["Idli", "Dosa", "Chettinad cuisine"],
        "address": None,
        "phone": None,
        "opening_hours": None,
        "approximate_price": None,
        "rating": None,
        "maps_url": None,
        "verified": False
    },
    {
        "name": "Kerala Local Food",
        "destination": "Kerala",
        "cuisine": "Kerala",
        "dishes": ["Appam", "Puttu", "Kerala meals"],
        "address": None,
        "phone": None,
        "opening_hours": None,
        "approximate_price": None,
        "rating": None,
        "maps_url": None,
        "verified": False
    },
    {
        "name": "Japanese Local Food",
        "destination": "Japan",
        "cuisine": "Japanese",
        "dishes": ["Sushi", "Ramen"],
        "address": None,
        "phone": None,
        "opening_hours": None,
        "approximate_price": None,
        "rating": None,
        "maps_url": None,
        "verified": False
    }
]

GUIDES = [
    {
        "name": None,
        "destination": "Tamil Nadu",
        "languages": ["Tamil", "English"],
        "expertise": ["Heritage", "Nature", "Local culture"],
        "experience_years": None,
        "certification": None,
        "contact": None,
        "charges": None,
        "rating": None,
        "availability": None,
        "verified": False,
        "consent_confirmed": False
    }
]

# ------------------------------------------
# REQUEST MODELS
# ------------------------------------------

class TripRequest(BaseModel):
    origin: str
    destination: str
    travel_date: date
    days: int = Field(default=3, ge=1, le=14)
    travellers: int = Field(default=2, ge=1, le=50)
    budget: float = Field(default=0, ge=0)
    interests: str = "Local attractions"
    transport: str = "Any"


class ChatRequest(BaseModel):
    question: str
    language: str = "en"


# ------------------------------------------
# BASIC API
# ------------------------------------------

@app.get("/")
def home():
    return {
        "name": "ExploreX",
        "tagline": "Explore the World. Travel Smart. Discover More.",
        "status": "Backend running",
        "api_docs": "/docs"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


# ------------------------------------------
# DESTINATION SEARCH
# ------------------------------------------

@app.get("/destinations")
def get_destinations(
    search: str = "",
    country: str = "",
    state: str = "",
    category: str = ""
):
    results = DESTINATIONS

    if search:
        results = [
            item for item in results
            if search.lower() in (
                item["name"] + " " +
                str(item["state"] or "") + " " +
                item["country"]
            ).lower()
        ]

    if country:
        results = [
            item for item in results
            if item["country"].lower() == country.lower()
        ]

    if state:
        results = [
            item for item in results
            if item["state"] and
            item["state"].lower() == state.lower()
        ]

    if category:
        results = [
            item for item in results
            if item["category"].lower() == category.lower()
        ]

    return {
        "count": len(results),
        "destinations": results
    }


@app.get("/destinations/{name}")
def destination_details(name: str):
    for item in DESTINATIONS:
        if item["name"].lower() == name.lower():
            return item

    return {"error": "Destination not found"}


# ------------------------------------------
# ATTRACTIONS, HOTELS, FOOD AND GUIDES
# ------------------------------------------

def filter_records(records, search, category):
    results = records

    if search:
        results = [
            item for item in results
            if search.lower() in str(item).lower()
        ]

    if category:
        results = [
            item for item in results
            if category.lower() in str(item).lower()
        ]

    return results


@app.get("/attractions")
def get_attractions(
    search: str = "",
    category: str = ""
):
    return {
        "attractions": filter_records(
            ATTRACTIONS, search, category
        )
    }


@app.get("/hotels")
def get_hotels(
    destination: str = "",
    category: str = ""
):
    return {
        "hotels": filter_records(
            HOTELS, destination, category
        )
    }


@app.get("/restaurants")
def get_restaurants(
    destination: str = "",
    cuisine: str = ""
):
    return {
        "restaurants": filter_records(
            RESTAURANTS, destination, cuisine
        )
    }


@app.get("/guides")
def get_guides(
    destination: str = "",
    language: str = ""
):
    results = filter_records(GUIDES, destination, "")

    if language:
        results = [
            guide for guide in results
            if language.lower() in str(guide["languages"]).lower()
        ]

    return {"guides": results}


# ------------------------------------------
# TRAVEL ITINERARY GENERATOR
# ------------------------------------------

@app.post("/itinerary")
def create_itinerary(trip: TripRequest):
    activities = [
        "Explore popular local attractions",
        "Discover regional food and culture",
        "Visit scenic places and local markets"
    ]

    itinerary = []

    for day in range(1, trip.days + 1):
        itinerary.append({
            "day": day,
            "activities": activities[(day - 1) % len(activities)],
            "interests": trip.interests
        })

    return {
        "origin": trip.origin,
        "destination": trip.destination,
        "travel_date": trip.travel_date,
        "days": trip.days,
        "travellers": trip.travellers,
        "budget": trip.budget,
        "transport": trip.transport,
        "itinerary": itinerary,
        "notice": (
            "Sample itinerary. Verify opening hours, "
            "weather, transport and booking details."
        )
    }


# ------------------------------------------
# MULTILINGUAL DEMO CHATBOT
# ------------------------------------------

ANSWERS = {
    "en": "I can help you explore destinations, local food, hotels and travel seasons. Check official sources for current travel details.",
    "hi": "मैं आपको पर्यटन स्थलों, स्थानीय भोजन, होटल और यात्रा के मौसम के बारे में जानकारी खोजने में मदद कर सकता हूँ।",
    "ta": "சுற்றுலா இடங்கள், உள்ளூர் உணவு, தங்குமிடங்கள் மற்றும் பயண காலங்களைத் தேர்ந்தெடுக்க உதவ முடியும்.",
    "te": "పర్యాటక ప్రదేశాలు, స్థానిక ఆహారం, హోటళ్లు మరియు ప్రయాణ కాలాలను కనుగొనడంలో సహాయం చేయగలను.",
    "bn": "আমি আপনাকে পর্যটন স্থান, স্থানীয় খাবার, হোটেল এবং ভ্রমণের উপযুক্ত সময় খুঁজে পেতে সাহায্য করতে পারি।"
}


@app.post("/chat")
def travel_chat(request: ChatRequest):
    language = request.language.lower()

    if language not in ANSWERS:
        language = "en"

    return {
        "question": request.question,
        "language": language,
        "answer": ANSWERS[language],
        "demo": True,
        "notice": "Connect an AI provider for generated travel answers."
    }


# ------------------------------------------
# API INFORMATION
# ------------------------------------------

@app.get("/api-info")
def api_info():
    return {
        "available_sections": [
            "destinations",
            "attractions",
            "hotels",
            "restaurants",
            "guides",
            "itinerary",
            "chat"
        ],
        "documentation": "/docs",
        "data_status": "Starter sample data; not live verified listings"
    }

