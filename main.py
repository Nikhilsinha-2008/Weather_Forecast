import streamlit as st
import plotly.express as px
import backend

st.title("Weather Forecast")
place = st.text_input(label="Place", key="--PLACE--")
days = st.slider(
    label="Days",
    key="--DAY--",
    max_value=15,
    min_value=1,
    help="Select The number of days of Forecast",
)
option = st.selectbox(
    label="Select The Data to View", options=("Temperature", "Sky"), key="--Options--"
)
if place != "":
    st.subheader(f"{option} for the next {days} days in {place.title()}")
    # The data points
    plot_x, plot_y = backend.get_data(place=place, day_to_forecast=days, kind=option)  # type: ignore
    # Plotly --> Interactive WEB graphs
    # Line graph
    figure = px.line(x=plot_x, y=plot_y, labels={"x": "Dates", "y": "Temperature"})

    st.plotly_chart(figure)
