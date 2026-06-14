import streamlit as st

from services.supabase_service import (
    get_leaderboard
)

st.title("🏆 Leaderboard")

leaderboard = get_leaderboard()

if len(leaderboard) == 0:

    st.info(
        "No predictions scored yet."
    )

else:

    leaderboard.columns = [
        "User",
        "Points"
    ]

    st.dataframe(
        leaderboard,
        use_container_width=True
    )