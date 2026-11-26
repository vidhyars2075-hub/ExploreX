# ExploreX AI travel assistant and budget API

This adds an AI-backed API alongside the existing backend. The API key remains exclusively in the backend environment; never put it in `index.html`, JavaScript, or a committed environment file.

## Run locally

From the repository root:

```bash
python -m pip install -r backend/requirements-ai.txt
export OPENAI_API_KEY='your-provider-key'
export EXPLOREX_ALLOWED_ORIGINS='http://localhost:8000'
uvicorn backend.ai_api:app --reload --port 8000
```

Configure `OPENAI_API_KEY` in your hosting provider's secret/environment settings. Optional `OPENAI_MODEL` and `OPENAI_BASE_URL` settings support an OpenAI-compatible chat-completions API. The service returns a clear 503 if no key is configured; it does not fabricate demo AI answers.

The website calls `/api/chat` and `/api/itinerary` on the same origin. If frontend and backend are hosted separately, set `window.EXPLOREX_API_BASE_URL` to the backend origin before the inline page script loads, and set `EXPLOREX_ALLOWED_ORIGINS` to the exact frontend origin(s). Health endpoint: `/health`.

## Budget estimate

The API itemizes transport, accommodation, food, local travel, attraction tickets, and a total. Defaults use rough illustrative INR allowances and optional USD/EUR/GBP conversions. These deliberately simple allowances are not live fare/hotel data, quotes, verified prices, or bookings. The response includes assumptions and an explicit estimate notice. Tune the assumptions in `backend/ai_api.py` for your product, and obtain reliable route/provider data before presenting market prices.

The assistant handles broad travel questions and politely redirects non-travel requests. For trip planning, it uses supplied trip details and asks for missing information in the conversation. The existing destination, hotel, food, guide, season, map, favorites, search, itinerary, language, and voice UI sections remain on the site.
