import requests
import streamlit as st
from datetime import datetime,timedelta

import os
import requests

# from dotenv import load_dotenv
from datetime import datetime
from datetime import timedelta

# load_dotenv()
API_KEY="0045599b3b6b9df1b849c15f9ccb9c1c"


HEADERS = {
    "x-apisports-key": API_KEY
}


def get_tomorrow_worldcup_matches():

    tomorrow = (
        datetime.utcnow() +
        timedelta(days=1)
    ).strftime("%Y-%m-%d")

    response = requests.get(
        "https://v3.football.api-sports.io/fixtures",
        headers=HEADERS,
        params={
            # "league": 1,
            # "season": 2026,
            "date": tomorrow
        },
        timeout=30
    )

    response.raise_for_status()

    data = response.json()
    print([
        match
        for match in data["response"]
        if match["league"]["name"].lower() == "world cup"
    ])
    return [
        match
        for match in data["response"]
        if match["league"]["name"].lower() == "world cup"
    ]

