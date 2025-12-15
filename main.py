from fastapi import FastAPI
import google.generativeai as genai
import os
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware

load_dotenv() # Load environment variables from .env file

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], # Allow requests from your frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to Wesser Backend!"}

@app.get("/recommend_travel")
async def recommend_travel(weather: str):
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    if not gemini_api_key:
        return {"message": "Gemini API key not configured. Please set the GEMINI_API_KEY environment variable in the .env file."}

    genai.configure(api_key=gemini_api_key)
    model = genai.GenerativeModel('gemini-pro-latest') # Changed from 'gemini-pro' to 'gemini-pro-latest'

    prompt = f"As a travel recommendation AI, suggest a travel destination and activities given the weather condition: {weather}. Be concise and engaging."
    try:
        response = model.generate_content(prompt)
        return {"message": response.text}
    except Exception as e:
        return {"message": f"Error generating recommendation: {str(e)}"}




