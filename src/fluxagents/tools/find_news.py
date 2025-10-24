from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import requests
import os
from dotenv import load_dotenv
import json

# Charger le fichier .env
load_dotenv()

class GetNewsToolInput(BaseModel):
    """Input schema for GetNewsTool."""
    argument: str = Field(..., description="Description of the argument.")

class GetNewsTool(BaseTool):
    name: str = "News Tool"
    description: str = (
        "Get the latest news about agentic AI OR CrewAI OR LangGraph OR open-source AI OR multi-agent systems."
    )
    args_schema: Type[BaseModel] = GetNewsToolInput

    def _run(self, argument: str) -> str:
        api_key = os.getenv("NEWS_API_KEY")
        if not api_key:
            raise ValueError("NEWS_API_KEY non défini dans le fichier .env")

        url = "https://newsapi.org/v2/everything"
        params = {
            "q": "agentic AI OR CrewAI OR LangGraph OR open-source AI OR multi-agent systems",
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 5,
            "apiKey": api_key
        }

        response = requests.get(url, params=params)
        data = response.json()
        return json.dumps(data)
