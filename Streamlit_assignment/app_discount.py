import streamlit as st

price=st.number_input("Enter the product price",min_value=0.0)
discount_percentage=st.slider(label="Select Discount Percentage",min_value=0,max_value=50)
discounted_price=price - (price/100)*discount_percentage

if (st.button("Discounted Price")):
    st.success(f"Final Price: {discounted_price}")

    st.table([
    ["Type", "Price (₹)"],
    ["Before Discount", price],
    ["After Discount", discounted_price]
    ])
