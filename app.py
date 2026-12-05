import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("model.pkl")

# Title
st.title("Diabetic Predictor")

st.write("Enter patient  information to predict .")

# Inputs
Pregnancies = st.number_input("Pregnancies")
Glucose = st.number_input("Glucose")
BloodPressure = st.number_input("BloodPressure")
SkinThickness = st.number_input("SkinThickness")
Insulin = st.number_input("Insulin")
BMI = st.number_input("BMI")
DiabetesPedigreeFunction = st.number_input("DiabetesPedigreeFunction")
Age = st.number_input("Age")

# Prediction
if st.button("Predict"):

    input_data = pd.DataFrame({
        "Pregnancies": [Pregnancies],
        "Glucose": [Glucose],
        "BloodPressure": [BloodPressure],
        "SkinThickness": [SkinThickness],
        "Insulin": [Insulin],
        "BMI": [BMI],
         "DiabetesPedigreeFunction": [DiabetesPedigreeFunction],
          "Age": [Age],
    })

    st.write("### Input sent to model")
    st.write(input_data)

    prediction = model.predict(input_data)

    st.write("### Prediction")
    st.write(prediction)

    st.success(
        f"Predicted Yearly Amount Spent: {prediction[0]:.2f}"
    )