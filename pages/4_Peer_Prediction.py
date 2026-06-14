import streamlit as st
import pandas as pd

from services.supabase_service import (
    get_all_predictions
)

st.title("👥 Peer Predictions")

predictions = get_all_predictions()

if not predictions:
    st.info(
        "No predictions submitted yet."
    )
    st.stop()

df = pd.DataFrame(predictions)

# Create Match column
df["Match"] = (
    df["home_team"]
    + " vs "
    + df["away_team"]
)

# Dropdown
selected_match = st.selectbox(
    "Select Match",
    sorted(df["Match"].unique())
)

# Filter selected match
filtered_df = df[
    df["Match"] == selected_match
]

st.subheader(selected_match)

# Show predictions
st.dataframe(
    filtered_df[
        [
            "user_name",
            "predicted_home_score",
            "predicted_away_score",
            "points"
        ]
    ],
    use_container_width=True
)