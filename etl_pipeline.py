from src.api_client import fetch_weather
from config.config import API_KEY,CITIES

def run_etl():
    for c in CITIES:
        fetch_weather(API_KEY,c)