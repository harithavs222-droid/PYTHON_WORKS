import streamlit as st

st .title("calculator")

number1 = st.number_input("enter number1")
number2 = st.number_input("enter number2")

if st.button("Add"):
    result = number1+number2
    st.write(f"addition result{result}")
