
import streamlit as st
import pandas as pd

st.title("Zomato Dataset Explorer")

# Load dataset
df = pd.read_csv("zomato.csv", encoding="latin-1")

st.write("Select what you want to explore:")

option = st.selectbox(
    "Choose an option",
    ["Head", "Shape", "Describe", "Tail",
     "Null Values", "Column Names"]
)

if option == "Head":
    st.subheader("First 5 Rows")
    st.dataframe(df.head())

elif option == "Shape":
    st.subheader("Dataset Shape")
    st.write("Rows and Columns:", df.shape)

elif option == "Describe":
    st.subheader("Statistical Description")
    st.dataframe(df.describe())

elif option == "Tail":
    st.subheader("Last 5 Rows")
    st.dataframe(df.tail())

elif option == "Null Values":
    st.subheader("Missing Values")
    st.dataframe(df.isnull().sum())

elif option == "Column Names":
    st.subheader("Column Names")
    st.write(df.columns.tolist())


