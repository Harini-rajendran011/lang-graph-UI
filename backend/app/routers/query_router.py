# app/routers/query_router.py
from fastapi import APIRouter
from pydantic import BaseModel
from ..tools import general_tool, weather_tool, news_tool, dictionary_tool

router = APIRouter()

class Query(BaseModel):
    query: str

@router.post("/general")
def general(query: Query):
    result = general_tool(query.query)
    return {"result": result}

@router.post("/weather")
def weather(query: Query):
    result = weather_tool(query.query)
    return {"result": result}

@router.post("/news")
def news(query: Query):
    result = news_tool(query.query)
    return {"result": result}

@router.post("/dictionary")
def dictionary(query: Query):
    result = dictionary_tool(query.query)
    return {"result": result}
