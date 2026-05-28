"""
* Name         : api_request.py
* Author       : Jean Alvarez Robles
* Created      : 12/11/2025
* Module       : 16
* Topic        : Final Project
* Description  : This API requests is to acquire more information about the recommended movie passing the title and the
*                API key as parameters, without the key, the API will not work.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.
"""

import requests
import re

API_KEY = "8addd4ed"

BASE_URL = "https://www.omdbapi.com/"

def clean_movie_title(title):

    if not title:
        return title
    cleaned = re.sub(r"\s*\(.*\)$", "", title).strip()
    return cleaned or title.strip()

def fetch_movie_details(title: str):
    if not API_KEY:
        return None

    cleaned_title = clean_movie_title(title)

    params = {
        "t": cleaned_title,
        "apikey": API_KEY,
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get("Response") == "False":
            return None

        return {
            "year": data.get("Year"),
            "rated": data.get("Rated"),
            "runtime": data.get("Runtime"),
            "imdb_rating": data.get("imdbRating"),
            "plot": data.get("Plot"),
        }

    except Exception:
        return None
