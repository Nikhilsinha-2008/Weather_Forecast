import streamlit as st
import plotly.express as px
import pandas as pd

st.title("In Search Of Happiness")

x_axis = st.selectbox(
    label="Choose the Data for X-Axis",
    key="--X-AXIS--",
    options=(
        "Happiness",
        "GDP",
        "Corruption",
        "Generosity",
        "Freedom_To_Make_Life_Choices",
        "Social_Support",
        "Life_Expectancy",
    ),
)
y_axis = st.selectbox(
    label="Choose the Data for Y-Axis",
    key="--Y-AXIS--",
    options=(
        "Happiness",
        "GDP",
        "Corruption",
        "Generosity",
        "Freedom_To_Make_Life_Choices",
        "Social_Support",
        "Life_Expectancy",
    ),
)
st.subheader(f"{x_axis} V/s {y_axis}")
# Loading DataFrame
df = pd.read_csv("happy.csv")
# Data Points
plot_x = df[f"{x_axis.lower()}"]
plot_y = df[f"{y_axis.lower()}"]
# Plotting the graph
figure = px.scatter(x=plot_x, y=plot_y, labels={"x": x_axis, "y": y_axis})

st.plotly_chart(figure)
