# streamlit, plotly, matplotlib, geopandas

import streamlit as st
import pandas as pd

# Basic UI
st.title("hello sir")
st.subheader("sir this is my app")
st.text("this is my first interactive app")
st.write("choose any thing")

cha = st.selectbox("r u excited:", ["yes", "no"])
if cha == "yes":
    st.write("yesss")
else:
    st.write("nooo")

st.success("great lets start")

if st.button("start"):
    st.success("so this app is for practice")

color_type = st.radio("pick the color:", ["blue", "yellow", "green"])

if color_type == "blue":
    st.write("blue is water")
if color_type == "yellow":
    st.write("yellow is my fav color")
if color_type == "green":
    st.write("green is grass")

fruit = st.selectbox("select aa fruit:", ["apple", "mango", "cherry"])

value = st.slider("random:", 6, 9)

marks = st.number_input("marks", min_value=5, max_value=100, step=2)

name = st.text_input("enter your name")
if name:
    st.write(f"welcome, {name}.")

st.date_input("your age")

# Columns
col1, col2 = st.columns(2)

with col1:
    st.header("class_of_students")
    st.button("2nd")

with col2:
    st.header("name")
    st.button("anjali")

# Image
st.image(
    "https://www.campusoption.com/images/articles/10_01_23_060135_DRDO.jpg",
    width=500
)

# Sidebar
st.sidebar.selectbox("pikachu bar", ["pikachu1", "pikachu2"])

# Expander
with st.expander("there was a girl"):
    st.write("she was in akgec")
    st.write("she was not that intelligent")

# File Upload Section
file = st.file_uploader("upload csv file", type=["csv"])

st.subheader("data")

if file is not None:
    df = pd.read_csv(file)
    st.dataframe(df)
else:
    st.info("please upload a csv file to display data")
