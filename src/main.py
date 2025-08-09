import sqlite3
from pathlib import Path
import os
import json
import asyncio
from typing import List
from pydantic import BaseModel
from dotenv import load_dotenv
from serpapi import GoogleSearch
from openai import AsyncOpenAI
from agents import (
    Agent,
    OpenAIChatCompletionsModel,
    Runner,
    function_tool,
    set_tracing_disabled,
)
import requests
from bs4 import BeautifulSoup
import logfire



# Load environment variables
load_dotenv()

BASE_URL = os.getenv("BASE_URL")
API_KEY = os.getenv("API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")
GOOGLE_KEY = os.getenv("GOOGLE_KEY")

BASE_DIR = Path(__file__).resolve().parent.parent 

# # Setup logging and instrumentation
logfire.configure()
logfire.instrument_openai_agents()
import sqlite3

def HeartDiseaseDBTool(query: str):
    """
    Query the HeartDisease SQLite database and return results as related by query.

    Note: The heart_disease table columns are:
    age,sex[1=male, 0=female],cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal,target
    """
    db_path = BASE_DIR / 'data' / 'sql' / 'heart_disease.db'
    print(f"Querying HeartDisease DB at: {db_path}")

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()

    return rows


def CancerDBTool(query: str):
    """
    Query the Cancer SQLite database and return results as related by query.

    Note: The cancer table columns are:
    Age,Gender[1=male, 0=female,BMI,Smoking,GeneticRisk,PhysicalActivity,AlcoholIntake,CancerHistory,Diagnosis
    """
    db_path = BASE_DIR / 'data' / 'sql' / 'cancer.db'
    print(f"Querying Cancer DB at: {db_path}")

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()

    return rows


def DiabetesDBTool(query: str):
    """
    Query the Diabetes SQLite database and return results as related by query.

    Note: The diabetes table columns are:
    Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age,Outcome
    """
    db_path = BASE_DIR / 'data' / 'sql' / 'diabetes.db'
    print(f"Querying Diabetes DB at: {db_path}")
    print(f"Query: {query}")

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()

    return rows


def get_page_text(url):
    try:
        if(url == ""):
            return ""
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            soup = BeautifulSoup(r.text, 'html.parser')
            paragraphs = soup.find_all('p')
            text = "\n".join(p.get_text() for p in paragraphs)
            return text
    except Exception as e:
        print(f"Error fetching {url}: {e}")
    return ""


def search(topic: str) -> List[dict]:
    """Search general content based on user topic, using Web Search tool for medical queries."""
    medical_keywords = ["definition", "symptoms", "cure"]

    # Check if topic matches our medical keyword rule
    if any(word.lower() in topic.lower() for word in medical_keywords):
        params = {
            "engine": "google",
            "q": topic,
            "hl": "en",
            "api_key": GOOGLE_KEY,
        }
        results = GoogleSearch(params).get_dict()
      
        return [
            {
                "title": item.get("title", ""),
                "link": item.get("link", ""),
                "snippet": get_page_text(item.get("link", ""))
            }
            for item in results.get("organic_results", [])[:5]
        ]
    else:
        print("Skipping web search — topic not related to definition, symptoms, or cure.")
        return []



# OpenAI client
client = AsyncOpenAI(base_url=BASE_URL, api_key=API_KEY)


# Create the agent
agent = Agent(
    name="MedBot",
    instructions="""
    You are a medical assistant bot. Use prompt Max size: 8000 tokens. don't over this

    When a user asks a question related to heart disease, diabetes, or cancer, 
    analyze the question and create an appropriate SQL query to retrieve data 
    from the respective SQLite databases (heart, cancer, diabetes). 
    Use the query results to answer the user's question in clear, human language.

    If the question is not related to these diseases or databases, 
    use the web search tool to find relevant medical information online.

   
    """,
    tools=[
        function_tool(HeartDiseaseDBTool),
        function_tool(CancerDBTool),
        function_tool(DiabetesDBTool),
        function_tool(search),
    ],
    model=OpenAIChatCompletionsModel(model=MODEL_NAME, openai_client=client),
)

# print("=============== Cancer =============")
# CancerDBTool("SELECT * FROM cancer LIMIT 5")

# print("=============== Heart Disease =============")
# HeartDiseaseDBTool("SELECT * FROM heart_disease LIMIT 5")

# print("=============== diabetes =============")
# DiabetesDBTool("SELECT * FROM diabetes LIMIT 5")

# Example usage of search function
# print("=============== Search =============")
# results = search("What is symptoms of diabetes?")
# for result in results:
#     print("=======================")
#     print(f"Title: {result['title']}\nLink: {result['link']}\nSnippet: {result['snippet']}\n")

async def main():
    print("🔍 Welcome to Medical Assit!")
    while True:
        user_input = input("\n🧠 Ask me anything (or type 'exit'): ")
        if user_input.lower() == "exit":
            break
        try:
            result = await Runner.run(agent, user_input)
            print("\n✅ FINAL RESPONSE:")
            
            # Handle different output types
            if hasattr(result.final_output, 'model_dump'):
                # Pydantic model
                output = result.final_output.model_dump()
            elif isinstance(result.final_output, list) and result.final_output and hasattr(result.final_output[0], 'model_dump'):
                # List of Pydantic models
                output = [item.model_dump() for item in result.final_output]
            else:
                # Already serializable
                output = result.final_output
                
            print(json.dumps(output, indent=2, ensure_ascii=False))
        except Exception as e:
            print("❌ Error:", str(e))

if __name__ == "__main__":
    asyncio.run(main())

