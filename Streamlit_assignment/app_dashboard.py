import streamlit as st

st.title("Simple Sales Dashboard")
st.markdown("Monthly Sales Overview")

month=st.selectbox(label="Month",options=['January','February','March','April'])

sales={
    "January":1200,
    "February":1500,
    "March":900,
    "April":2000
}

st.metric("Selected Month's sales",value=f"{sales[month]}")

st.bar_chart(list(sales.values()))