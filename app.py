import streamlit as st
import pickle
import numpy as np
st.set_page_config(page_title="Flight Price Prediction",layout="centered")

# Load model
import requests

url = "https://drive.google.com/uc?export=download&id=1yeE_pWp8OWlkfFKNiINLAsNme-zogZiu"

with open("flight_model.pkl", "wb") as f:
    f.write(requests.get(url).content)

model = pickle.load(open("flight_model.pkl", "rb"))

st.title(" Flight Price Prediction")
st.markdown("### Predict Flight Ticket Price")
st.markdown("----")

# Inputs
st.write("Enter flight details:")
airline = st.selectbox("Airline", ["IndiGo", "Air India", "Jet Airways", "SpiceJet"])
source = st.selectbox("Source", ["Delhi", "Kolkata", "Mumbai", "Chennai"])
destination = st.selectbox("Destination", ["Cochin", "Hyderabad", "New Delhi"])

stops = st.selectbox("Total Stops", [0, 1, 2, 3], key="stops")
duration = st.number_input("Duration (in minutes)", value=60)
journey_day = st.slider("Journey Day", 1, 31, 1)
journey_month = st.slider("Journey Month", 1, 12, 1)
dep_hour = st.number_input("Departure Hour", 0, 23)
dep_min = st.number_input("Departure Minute", 0, 59)
arr_hour = st.number_input("Arrival Hour", 0, 23)
arr_min = st.number_input("Arrival Minute", 0, 59)

# Prediction
if st.button("Predict Price"):

    # Create array with 26 features (all zeros)
    input_data = np.zeros((1, 26))

    # Fill your known inputs
    input_data[0][0] = duration
    input_data[0][1] = stops
    input_data[0][2] = journey_day
    input_data[0][3] = journey_month
    input_data[0][4] = dep_hour
    input_data[0][5] = dep_min
    input_data[0][6] = arr_hour
    input_data[0][7] = arr_min

     # Airline encoding
    if airline == "IndiGo":
        input_data[0][8] = 1
    elif airline == "Air India":
        input_data[0][9] = 1
    elif airline == "Jet Airways":
        input_data[0][10] = 1
    elif airline == "SpiceJet":
        input_data[0][11] = 1

    # Source encoding
    if source == "Delhi":
        input_data[0][20] = 1
    elif source == "Kolkata":
        input_data[0][21] = 1
    elif source == "Mumbai":
        input_data[0][22] = 1
    elif source == "Chennai":
        input_data[0][23] = 1

    #  Destination encoding
    if destination == "Cochin":
        input_data[0][24] = 1
    elif destination == "Hyderabad":
        input_data[0][25] = 1

    # Predict
    prediction = model.predict(input_data)
    st.info("Price depends on airline, Stops ,Duration, and journey date.")

    st.markdown(f"## Estimated Price: ₹ {int(prediction[0])}")
   