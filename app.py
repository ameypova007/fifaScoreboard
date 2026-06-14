import streamlit as st
from services.scoring import main

# main()
st.set_page_config(
    page_title="FIFA Predictor",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ FIFA World Cup Predictor")

st.markdown("""
### Rules

- Exact score = 3 points
- Correct winner = 2 points
- Wrong prediction = 0 points

Use the sidebar to navigate.
""")

st.image(
    "https://images.unsplash.com/photo-1574629810360-7efbbe195018",
    use_container_width=True
)
