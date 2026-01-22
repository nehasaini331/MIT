import streamlit as st

st.title("basic calculator")


num1 = st.number_input("enter first name")
num2 = st.number_input("enter second name")

 operation=st.selectbox("choose operations",["add","multiply","sun","divide"])

if st.button("calculator"):
 if operations == "add":
  st.write(num1 + num2)

 elif operations == "sub":
  st.write(num1-num2)
  
 elif operation == "divide":
  st.write(num1/num2)

 elif operation == "multiply":
  st.write(num1*num2)  
