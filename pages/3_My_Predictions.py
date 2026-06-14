import streamlit as st

from services.supabase_service import (
    get_predictions_by_user

)

st.title("📋 My Predictions")

st.image(
    "https://images.unsplash.com/photo-1522778119026-d647f0596c20",
    use_container_width=True
)

user_name = st.text_input(
    "Enter Your Name"
)

if not user_name:
    st.stop()

df = get_predictions_by_user(
    user_name.strip()
)

if len(df) == 0:

    st.info(
        "No predictions found."
    )

else:

    df = df[
        [
            "home_team",
            "away_team",
            "predicted_home_score",
            "predicted_away_score",
            "points"
        ]
    ]

    df.columns = [
        "Home",
        "Away",
        "Pred Home",
        "Pred Away",
        "Points"
    ]

    st.dataframe(
        df,
        use_container_width=True
    )



