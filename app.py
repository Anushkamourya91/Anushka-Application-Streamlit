import streamlit as st
import pickle

# Loading the pre-trained model
with open("linear_model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("My First Application")
st.header("Lets try something new!")
st.write("Abb sab chota likhega yeh.")

# User input
hr = st.number_input("Please enter your number of hours:")
bt = st.button("Press me!")

# Prediction logic
op = model.predict([[hr]])[0]
op = str(op)

if bt:
    if hr:
        st.success(f"You will get : {op[:5]}")
    else:
        st.error("Please enter some input")
