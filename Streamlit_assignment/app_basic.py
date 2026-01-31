import streamlit as st
st.title("Welcome To Streamlit!")
name=st.text_input("Enter your name")
if (st.button("Greet Me")):
    st.write(f"Hello, {name}!")