#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import streamlit as st
import joblib
import numpy as np
model = joblib.load('Classification.pkl')
st.set_page_config(page_title='Diabetes', page_icon="🩺")
st.title('🩺 Diabetes Prediction')
st.write('Enter the feature values below to predict the diabetes')

Pregnancies = st.number_input('Pregnancies', min_value = 0.0, format = '%.2f')
Glucose = st.number_input("Glucose", min_value = 0.0, format = '%.2f')
BloodPressure = st.number_input("BloodPressure", min_value = 0.0, format = '%.2f')
SkinThickness = st.number_input("SkinThickness", min_value = 0.0, format = '%.2f')
Insulin = st.number_input("Insulin", min_value = 0.0, format = '%.2f')
BMI = st.number_input("BMI", min_value = 0.0, format = '%.2f')
DiabetesPedigreeFunction = st.number_input('DiabetesPedigreeFunction', min_value = 0.0, format = '%.2f')
Age = st.number_input("Age", min_value= 0.0, format = '%.2f')
if st.button("Predict Diabetes"):
    input_data = np.array([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])
    prediction = model.predict(input_data)
    if prediction == 1:
        st.error("🔴 Have diabetes")
    else:
        st.success("🟢 No diabetes")

