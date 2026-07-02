import streamlit as st
st.title("BMI CALCULATOR")
height_in_cm=st.number_input("enter height in cm")
weight_in_kg=st.number_input("enter weight in kg ")

if st.button("BMI"):
    height_in_meter =height_in_cm/100

    bmi=(weight_in_kg)/height_in_meter**2
    st.Sucess(f"bmi is{bmi}")
