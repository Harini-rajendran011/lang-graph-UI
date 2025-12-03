from fastapi import FastAPI
from pydantic import BaseModel
import os
import requests
from google import genai
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

class Query(BaseModel):
    query: str

# Load API keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

# Initialize Gemini
gemini_client = genai.Client(api_key=GEMINI_API_KEY)


# ---------------------- GENERAL Q&A TOOL ----------------------
@app.post("/query/general")
def general_qa(query: Query):
    try:
        response = gemini_client.models.generate_content(
            model="gemini-2.0-flash",
            contents=query.query
        )
        return {"result": response.text}
    except Exception as e:
        return {"result": f"Gemini Error: {e}"}


# ---------------------- WEATHER TOOL ----------------------
@app.post("/query/weather")
def get_weather(query: Query):
    try:
        city = query.query.strip()

        url = f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={city}"
        data = requests.get(url).json()

        # Handle error responses
        if "error" in data:
            return {"result": f"Weather API Error: {data['error']['message']}"}

        location = data["location"]["name"]
        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]

        return {"result": f"Weather in {location}: {temp}°C, {condition}"}

    except Exception as e:
        return {"result": f"Weather API error: {e}"}


# ---------------------- NEWS TOOL ----------------------
@app.post("/query/news")
def news(query: Query):
    try:
        url = f"https://newsapi.org/v2/everything?q={query.query}&apiKey={NEWS_API_KEY}"
        data = requests.get(url).json()

        if data.get("status") != "ok":
            return {"result": "Error fetching news."}

        articles = data.get("articles", [])
        if not articles:
            return {"result": "No news found."}

        headlines = [f"- {a['title']}" for a in articles[:5]]
        return {"result": "\n".join(headlines)}

    except Exception as e:
        return {"result": f"News API error: {e}"}


# ---------------------- DICTIONARY TOOL ----------------------
@app.post("/query/dictionary")
def dictionary(query: Query):
    try:
        url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{query.query}"
        data = requests.get(url).json()

        if isinstance(data, dict) and "title" in data:
            return {"result": "No meaning found."}

        meaning = data[0]["meanings"][0]["definitions"][0]["definition"]
        return {"result": meaning}

    except Exception:
        return {"result": "No meaning found."}
