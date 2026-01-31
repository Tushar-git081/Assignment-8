import streamlit as st

product_name=st.sidebar.text_input("Enter the product name")
category=st.sidebar.selectbox(label="Category",options=['Electronic','Accessories','Wearables','Gaming','Cloths'])
price=st.sidebar.number_input("Price",min_value=0.0)
if (st.sidebar.button("Add product")):
    st.success(f"Product Added Successfully")
    st.text(f"Product Name : {product_name}\nCategory : {category}\nPrice : {price}")
