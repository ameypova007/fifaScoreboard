import streamlit as st

from datetime import datetime
from datetime import timezone
from services.match import get_matches

matches = get_matches()

from services.supabase_service import (
    save_prediction
)

st.title("⚽ Predict Tomorrow's Matches")

st.image(
    "https://images.unsplash.com/photo-1517466787929-bc90951d0974",
    use_container_width=True
)


user_name = st.text_input(
    "Your Name"
)

if not user_name:
    st.info("Enter your name first")
    st.stop()


# matches = get_tomorrow_worldcup_matches()

from datetime import datetime, timezone

if not matches:
    st.warning(
        "No World Cup matches found."
    )
    st.stop()

for match in matches:

    fixture_id = match["fixture_id"]

    fixture_date = match["fixture_date"]

    home_team = match["home_team"]

    away_team = match["away_team"]

    kickoff = datetime.fromisoformat(
        fixture_date
    )

    st.divider()

    st.subheader(
        f"{home_team} vs {away_team}"
    )

    st.caption(
        kickoff.strftime(
            "%d %b %Y %H:%M UTC"
        )
    )

    col1, col2 = st.columns(2)

    home_score = col1.number_input(
        f"{home_team} Score",
        min_value=0,
        max_value=20,
        value=0,
        key=f"h_{fixture_id}"
    )

    away_score = col2.number_input(
        f"{away_team} Score",
        min_value=0,
        max_value=20,
        value=0,
        key=f"a_{fixture_id}"
    )

    prediction_closed = (
        datetime.now(timezone.utc)
        >= kickoff
    )

    if prediction_closed:

        st.warning(
            "Prediction Closed"
        )

    else:

        if st.button(
            "Save Prediction",
            key=f"btn_{fixture_id}"
        ):

            save_prediction(
                user_name=user_name,
                fixture_id=fixture_id,
                fixture_date=fixture_date,
                home_team=home_team,
                away_team=away_team,
                home_score=home_score,
                away_score=away_score
            )

            st.success(
                f"Prediction saved for {home_team} vs {away_team}"
            )