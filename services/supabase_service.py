from supabase import create_client
# from dotenv import load_dotenv

import os
import pandas as pd

# load_dotenv()

SUPABASE_URL = "https://lwkkrqerttstbpdfpdyv.supabase.co"
SUPABASE_KEY = "sb_publishable_xq-AVxmfaSN51ZmBm8GDVQ_f-lDgSDx"

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)


def save_prediction(
    user_name,
    fixture_id,
    fixture_date,
    home_team,
    away_team,
    home_score,
    away_score
):
    print("in save prediction")
    existing = (
        supabase
        .table("predictions")
        .select("id")
        .eq("user_name", user_name.strip())
        .eq("fixture_id", fixture_id)
        .execute()
    )

    if existing.data:
        print("existing")
        return {
            "success": False,
            "message": "🚫 Don't be greedy, mate! You've already predicted this match. One crystal ball per customer. 🔮😏"
        }

    (
        supabase
        .table("predictions")
        .insert(
            {
                "user_name": user_name.strip(),
                "fixture_id": fixture_id,
                "fixture_date": fixture_date,
                "home_team": home_team,
                "away_team": away_team,
                "predicted_home_score": home_score,
                "predicted_away_score": away_score
            }
        )
        .execute()
    )

    return {
        "success": True,
        "message": "✅ Prediction saved! May the football gods be in your favor. ⚽🙏"
    }


def get_predictions_by_user(user_name):

    response = (
        supabase
        .table("predictions")
        .select("*")
        .eq("user_name", user_name)
        .order("fixture_date")
        .execute()
    )

    return pd.DataFrame(response.data)


def get_leaderboard():

    response = (
        supabase
        .table("predictions")
        .select("user_name,points")
        .execute()
    )

    df = pd.DataFrame(response.data)

    if len(df) == 0:
        return pd.DataFrame(
            columns=["user_name", "points"]
        )

    leaderboard = (
        df.groupby("user_name", as_index=False)
        .agg({"points": "sum"})
        .sort_values(
            "points",
            ascending=False
        )
    )

    leaderboard.index = (
        leaderboard.index + 1
    )

    return leaderboard

def get_all_predictions():

    response = (
        supabase
        .table("predictions")
        .select(
            """
            user_name,
            home_team,
            away_team,
            predicted_home_score,
            predicted_away_score,
            points
            """
        )
        .order("user_name")
        .execute()
    )

    return response.data