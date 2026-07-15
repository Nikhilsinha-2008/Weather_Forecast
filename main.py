import streamlit as st

st.title("Weather Forecast")
place = st.text_input(label="Place", key="--PLACE--")
days = st.slider(
    label="Days",
    key="--DAY--",
    max_value=5,
    min_value=1,
    help="Select The number of days of Forecast",
)
option = st.selectbox(
    label="Select The Data to View", options=("Temperature", "Sky"), key="--Options--"
)
if place != "":
    st.subheader(f"{option} for the next {days} days in {place.title()}")
st.session_state
print(days)
