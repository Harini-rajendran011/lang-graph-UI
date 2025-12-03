# app/tools.py
from .gemini_llm import get_gemini_llm

llm = get_gemini_llm()

def general_tool(query: str):
    return llm(query)

def weather_tool(query: str):
    return f"Weather info for: {query}"

def news_tool(query: str):
    return f"News articles for: {query}"

def dictionary_tool(query: str):
    return f"Dictionary meaning for: {query}"
