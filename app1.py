import streamlit as st
import pandas as pd
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

# App title
st.title("Loan Approval Prediction App")

st.write("Enter Applicant Details")

# Inputs
Gender = st.selectbox("Gender", ["Male", "Female"])

Married = st.selectbox("Married", ["Yes", "No"])

Dependents = st.selectbox(
    "Dependents",
    ["0", "1", "2", "3+"]
)

Education = st.selectbox(
    "Education",
    ["Graduate", "Not Graduate"]
)

Self_Employed = st.selectbox(
    "Self Employed",
    ["Yes", "No"]
)

ApplicantIncome = st.number_input(
    "Applicant Income",
    min_value=0
)

CoapplicantIncome = st.number_input(
    "Coapplicant Income",
    min_value=0.0
)

LoanAmount = st.number_input(
    "Loan Amount",
    min_value=0.0
)

Loan_Amount_Term = st.number_input(
    "Loan Amount Term",
    min_value=0.0
)

Credit_History = st.selectbox(
    "Credit History",
    [1.0, 0.0]
)

Property_Area = st.selectbox(
    "Property Area",
    ["Urban", "Semiurban", "Rural"]
)

# Predict Button
if st.button("Predict"):

    input_data = pd.DataFrame({
        'Gender': [Gender],
        'Married': [Married],
        'Dependents': [Dependents],
        'Education': [Education],
        'Self_Employed': [Self_Employed],
        'ApplicantIncome': [ApplicantIncome],
        'CoapplicantIncome': [CoapplicantIncome],
        'LoanAmount': [LoanAmount],
        'Loan_Amount_Term': [Loan_Amount_Term],
        'Credit_History': [Credit_History],
        'Property_Area': [Property_Area]
    })

    prediction = model.predict(input_data)

    if prediction[0] == 0:
        st.success("Loan Approved ✅")
    else:
        st.error("Loan Rejected ❌")