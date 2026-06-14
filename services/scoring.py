import os
import requests

# from dotenv import load_dotenv
from supabase import create_client

# --------------------------------------------------
# Config
# --------------------------------------------------

# load_dotenv()

SUPABASE_URL = "https://lwkkrqerttstbpdfpdyv.supabase.co"
SUPABASE_KEY = "sb_publishable_xq-AVxmfaSN51ZmBm8GDVQ_f-lDgSDx"

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)

API_FOOTBALL_KEY = "0045599b3b6b9df1b849c15f9ccb9c1c"



HEADERS = {
    "x-apisports-key": API_FOOTBALL_KEY
}

# --------------------------------------------------
# Scoring Logic
# --------------------------------------------------

def calculate_points(
    predicted_home,
    predicted_away,
    actual_home,
    actual_away
):

    # Exact score
    if (
        predicted_home == actual_home
        and predicted_away == actual_away
    ):
        return 3

    predicted_result = (
        predicted_home > predicted_away
    ) - (
        predicted_home < predicted_away
    )

    actual_result = (
        actual_home > actual_away
    ) - (
        actual_home < actual_away
    )

    if predicted_result == actual_result:
        return 2

    return 0


# --------------------------------------------------
# Fetch Actual Match Result
# --------------------------------------------------

def get_fixture_result(fixture_id):

    response = requests.get(
        "https://v3.football.api-sports.io/fixtures",
        headers=HEADERS,
        params={
            "id": fixture_id
        },
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    if not data["response"]:
        return None

    match = data["response"][0]

    status = match["fixture"]["status"]["short"]

    finished_statuses = [
        "FT",
        "AET",
        "PEN"
    ]

    if status not in finished_statuses:
        return None

    return {
        "home_score": match["goals"]["home"],
        "away_score": match["goals"]["away"]
    }


# --------------------------------------------------
# Fetch Unscored Predictions
# --------------------------------------------------

def get_unscored_predictions():

    result = (
        supabase
        .table("predictions")
        .select("*")
        .eq("scored", False)
        .execute()
    )

    return result.data


# --------------------------------------------------
# Update Prediction
# --------------------------------------------------

def update_prediction(
    prediction_id,
    actual_home,
    actual_away,
    points
):

    (
        supabase
        .table("predictions")
        .update(
            {
                "actual_home_score": actual_home,
                "actual_away_score": actual_away,
                "points": points,
                "scored": True
            }
        )
        .eq("id", prediction_id)
        .execute()
    )


# --------------------------------------------------
# Main
# --------------------------------------------------

def main():

    predictions = get_unscored_predictions()

    print(
        f"Found {len(predictions)} unscored predictions"
    )

    for prediction in predictions:

        fixture_id = prediction["fixture_id"]

        result = get_fixture_result(
            fixture_id
        )

        if result is None:

            print(
                f"Fixture {fixture_id} not finished"
            )

            continue

        points = calculate_points(
            prediction["predicted_home_score"],
            prediction["predicted_away_score"],
            result["home_score"],
            result["away_score"]
        )

        update_prediction(
            prediction_id=prediction["id"],
            actual_home=result["home_score"],
            actual_away=result["away_score"],
            points=points
        )

        print(
            f"Prediction {prediction['id']} "
            f"scored => {points} points"
        )

    print("Scoring complete")


if __name__ == "__main__":
    main()