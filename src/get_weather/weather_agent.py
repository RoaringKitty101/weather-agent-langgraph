from __future__ import annotations

import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

from .weather_tools import get_weather

SYSTEM_PROMPT = (
    "You are a concise weather assistant. Use the get_weather tool for every "
    "weather question. Ask for a location if it is missing, and report the "
    "location returned by the tool. Do not invent forecasts or observations."
)


def create_weather_agent():
    """Create a Gemini-powered LangGraph weather agent."""
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set")

    model = ChatGoogleGenerativeAI(
        model="gemini-3.8-flash",
        temperature=0,
        google_api_key=api_key,
        request_timeout=30,
        retries=1,
    )
    return create_react_agent(model=model, tools=[get_weather], prompt=SYSTEM_PROMPT)
