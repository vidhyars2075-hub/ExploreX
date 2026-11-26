"""ExploreX AI travel assistant and illustrative trip budget API.

Run from the repository root with: uvicorn backend.ai_api:app --host 0.0.0.0 --port 8000
Configure OPENAI_API_KEY and (optionally) OPENAI_MODEL in the server environment.
"""
import os
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
import json

app = FastAPI(title="ExploreX Travel AI", version="1.0.0")
_origins = [x.strip() for x in os.getenv("EXPLOREX_ALLOWED_ORIGINS", "*").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=_origins, allow_methods=["GET", "POST"], allow_headers=["Content-Type"])

class Trip(BaseModel):
    origin: str = Field(min_length=1, max_length=160)
    destination: str = Field(min_length=1, max_length=160)
    travel_date: Optional[str] = None
    days: int = Field(default=3, ge=1, le=30)
    travellers: int = Field(default=1, ge=1, le=50)
    transport: str = "Any"
    hotel_type: str = "budget"
    currency: str = "INR"
    interests: str = "Local attractions"

class Chat(BaseModel):
    question: str = Field(min_length=1, max_length=4000)
    language: str = "en"
    trip: Optional[Trip] = None
    currency: str = "INR"

# Rough illustrative per-person round-trip travel, per-room/night lodging,
# and per-person daily costs. These are not market quotes and do not use live data.
CURRENCY_RATES = {"INR": 1, "USD": 0.012, "EUR": 0.011, "GBP": 0.0095}
SYMBOLS = {"INR": "₹", "USD": "$", "EUR": "€", "GBP": "£"}
HOTEL_PER_NIGHT = {"budget": 1800, "mid": 4500, "luxury": 11000}
TRANSPORT_PER_PERSON = {"any": 3500, "train": 1600, "bus": 1200, "car": 5000, "flight": 9000}


def estimate(trip: Trip, currency: str):
    code = currency.upper()
    if code not in CURRENCY_RATES:
        code = "INR"
    people, days = trip.travellers, trip.days
    rooms = max(1, (people + 1) // 2)
    factor = CURRENCY_RATES[code]
    transport = TRANSPORT_PER_PERSON.get(trip.transport.lower(), TRANSPORT_PER_PERSON["any"]) * people
    accommodation = HOTEL_PER_NIGHT.get(trip.hotel_type.lower(), HOTEL_PER_NIGHT["budget"]) * rooms * max(1, days - 1)
    food = 900 * people * days
    local = 500 * people * days
    attractions = 700 * people * days
    amounts = {"transport": transport, "accommodation": accommodation, "food": food, "local_travel": local, "attraction_tickets": attractions}
    converted = {key: round(value * factor) for key, value in amounts.items()}
    total = sum(converted.values())
    symbol = SYMBOLS[code]
    assumptions = (f"Illustrative {code} estimate for {people} traveller(s), {days} day(s), {trip.transport} transport and {trip.hotel_type} lodging. "
                   f"Assumes {rooms} shared room(s), {max(1, days - 1)} hotel night(s), approximate round-trip transport allowance and simple per-person daily allowances. "
                   "Route distance, season, taxes, exchange rates and actual provider prices are not checked. Estimates only—not live prices, a quote, or confirmed bookings.")
    return {"currency": code, "symbol": symbol, "items": [{"label": label, "amount": amount} for label, amount in converted.items()], "total": total, "assumptions": assumptions}

@app.get("/health")
def health():
    return {"status": "healthy", "ai_configured": bool(os.getenv("OPENAI_API_KEY"))}

@app.post("/api/itinerary")
def itinerary(trip: Trip):
    activities = ["Explore key attractions and local landmarks", "Discover regional food and cultural sites", "Enjoy scenic places and local markets"]
    days = [{"day": day, "suggestion": activities[(day - 1) % len(activities)], "focus": trip.interests} for day in range(1, trip.days + 1)]
    text = f"{trip.origin} → {trip.destination}\n{trip.travel_date or 'Dates not specified'} · {trip.days} day(s) · {trip.travellers} traveller(s)\nTransport: {trip.transport} · Hotel: {trip.hotel_type}\nInterests: {trip.interests}\n\n"
    text += "\n\n".join(f"Day {x['day']}: {x['suggestion']}\nSuggested focus: {x['focus']}" for x in days)
    return {"itinerary": days, "itinerary_text": text, "budget": estimate(trip, trip.currency), "notice": "Sample itinerary. Verify opening hours, weather, safety advisories, transport and bookings."}

@app.post("/api/chat")
def chat(payload: Chat):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="AI provider is not configured on the ExploreX backend.")
    trip = payload.trip
    budget = estimate(trip, payload.currency) if trip else None
    system = ("You are ExploreX, a helpful travel assistant. Answer questions about destinations, attractions, hotels, "
              "local food, transport, best seasons, languages, safety and trip planning. If a request is not travel-related, "
              "politely explain that ExploreX is a travel assistant and invite a travel question. Respond in the requested language "
              "when practical. Never claim current prices, opening hours, safety conditions, schedules, availability or bookings are verified; "
              "recommend checking official/current sources. For trip planning, ask concise follow-up questions for missing origin, destination, "
              "dates or duration, travellers, transport and hotel preference. If trip details are supplied, include a budget summary and explicitly "
              "label it as an illustrative estimate, not live pricing or a booking. Do not invent a confirmed itinerary.")
    context = {"question": payload.question, "response_language": payload.language, "trip_details": trip.model_dump() if trip else None, "budget_estimate": budget}
    body = json.dumps({"model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"), "messages": [{"role": "system", "content": system}, {"role": "user", "content": json.dumps(context, ensure_ascii=False)}], "temperature": 0.5}).encode()
    request = Request(os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1/chat/completions"), data=body, headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(request, timeout=45) as response:
            result = json.loads(response.read().decode())
        answer = result["choices"][0]["message"]["content"]
    except (HTTPError, URLError, TimeoutError, KeyError, IndexError, ValueError) as exc:
        raise HTTPException(status_code=502, detail="The configured AI provider could not generate a response. Please try again later.") from exc
    return {"answer": answer, "budget": budget, "ai_generated": True}
