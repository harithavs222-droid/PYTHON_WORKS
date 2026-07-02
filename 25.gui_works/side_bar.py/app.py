import streamlit as st

menu = st.sidebar.radio("select option",
                        
["Addition","subtraction","Multiplication"]
 )

if menu == "Addition":
    number1=st.number_input("enter number1")
    number2=st.number_input("enter number2")

    if st.button("Addition"):
         
         Result=number1+number2

         st.success(f"Addition result{Result}")

elif menu == "subtraction":
    number1=st.number_input("enter number1")
    number2=st.number_input("enter number2")

    if st.button("subtraction"):
         
         Result=number1-number2

         st.success(f"subtraction result{Result}")

elif menu == "Multiplication":
    number1=st.number_input("enter number1")
    number2=st.number_input("enter number2")

    if st.button("Multiplication"):
         
         Result=number1*number2

         st.success(f"Multiplication result{Result}")


