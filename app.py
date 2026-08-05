import streamlit as st
st.title("Salary Prediction")
experience = st.number_input("Years of Experience",min_value=0.0)

if st.button("Prediction"):
   salary = experience * 1000

   st.success(f"Predicted Salary:{salary}")