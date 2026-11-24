# Get Weather LangGraph Agent

A Python weather agent built with LangGraph and Google's Gemini API. It geocodes locations and retrieves current and daily weather from Open-Meteo; no weather API key is required.

## Setup

```powershell
py -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -e ".[dev]"
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Set `GEMINI_API_KEY` in `.env` using a key from [Google AI Studio](https://aistudio.google.com/apikey). Keep the key private and do not commit `.env`.

## Test

Run the automated tests:

```powershell
& .\.venv\Scripts\python.exe -m pytest -q
```

Check Open-Meteo independently of Gemini:

```powershell
& .\.venv\Scripts\python.exe -c "from get_weather.weather_tools import get_weather; print(get_weather.invoke({'location': 'Seattle'}))"
```

Check Gemini independently (this makes a small API request):

```powershell
@'
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
if not key:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")
model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0,
    google_api_key=key,
    request_timeout=30,
    retries=0,
)
print(model.invoke("Reply only with OK.").content)
'@ | & .\.venv\Scripts\python.exe -
```

If both checks pass, run the full agent:

```powershell
& .\.venv\Scripts\python.exe -m get_weather.cli "What is the weather in Seattle?"
```

## Troubleshooting

- The LangGraph `allowed_objects` deprecation warning is unrelated to request failures.
- Gemini `504 DEADLINE_EXCEEDED` means the API did not complete the request in time. The agent uses a 30-second request timeout and one retry; a persistent 504 needs to be retried later or reported to the Gemini API provider.
- `401` or `403` indicates an API key or project permission issue; `429` indicates quota or rate limiting.
- If the isolated checks pass but the full agent fails, rerun the command and inspect the resulting error. Do not share your API key.