import streamlit as st
import plotly.express as px


def get_data(number_day):
    dates = ["2022-10-22", "2022-10-23", "2022-10-24"]
    temp = [10, 20, 48]
    temps = [number_day + i for i in temp]

    return (dates, temps)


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
    # The data points
    plot_x, plot_y = get_data(days)
    # Plotly --> Interactive WEB graphs
    # Line graph
    figure = px.line(x=plot_x, y=plot_y, labels={"x": "Dates", "y": "Temperature"})

    st.plotly_chart(figure)
