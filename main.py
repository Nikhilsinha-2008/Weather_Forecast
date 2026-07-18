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
    try:
        # The data points
        # Chance of KeyError
        data, name = backend.get_data(place=place, day_to_forecast=days)
        st.subheader(f"{option} for the next {days} days in {name.title()}")
        plot_x = data["hourly"]["time"]

        match option:
            case "Temperature":
                plot_y = data["hourly"]["temperature_2m"]

                # Plotly --> Interactive WEB graphs
                # Line graph
                figure = px.line(
                    x=plot_x, y=plot_y, labels={"x": "Dates", "y": "Temperature"}
                )

                st.plotly_chart(figure)

            case "Sky":
                plot_y = data["hourly"]["weather_code"]
                # Taking the Sky Types
                sky_type = [backend.WMO_CODES[i] for i in plot_y]
                images_list = [backend.IMAGE_DICT[sky.title()] for sky in sky_type]  # type: ignore
                st.image(images_list, width=110)

    except KeyError:
        st.subheader("Oops!!! This Place Doesn't exist")
