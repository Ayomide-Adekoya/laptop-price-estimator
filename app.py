import streamlit as st
import pandas as pd
import joblib
import json

st.set_page_config(page_title="Laptop Price Estimator")

@st.cache_resource
def load_everything():
    model = joblib.load('rf_model.pkl')
    with open('columns.json') as f:
        columns = json.load(f)
    with open('choices.json') as f:
        choices = json.load(f)
    return model, columns, choices

model, columns, choices = load_everything()

st.title("Laptop Price Estimator")
st.write("Pick the specs and get an estimated price range.")

left, right = st.columns(2)
with left:
    brand = st.selectbox("Brand", choices['Brand'])
    cpu = st.selectbox("Processor", choices['CPU'])
    gpu = st.selectbox("Graphics", choices['GPU'])
    status = st.selectbox("Condition", ["New", "Refurbished"])
with right:
    ram = st.selectbox("RAM (GB)", choices['RAM'])
    storage = st.selectbox("Storage (GB)", choices['Storage'])
    storage_type = st.selectbox("Storage type", ["SSD", "eMMC"])
    screen = st.selectbox("Screen size (inches)", choices['Screen'])
touch = st.checkbox("Touchscreen")

if st.button("Estimate price"):
    row = pd.DataFrame([[0.0] * len(columns)], columns=columns)

    row['RAM'] = ram
    row['Storage'] = storage
    row['Screen'] = screen
    row['Touch'] = 1 if touch else 0
    row['Status'] = 1 if status == "Refurbished" else 0
    row['Storage type'] = 1 if storage_type == "eMMC" else 0

    for name in [f"Brand_{brand}", f"CPU_{cpu}", f"GPU_{gpu}"]:
        if name in row.columns:
            row[name] = 1

    price = model.predict(row)[0]
    low = price * 0.83
    high = price * 1.17

    st.subheader(f"Estimated price: {price:,.0f}")
    st.write(f"Likely range: {low:,.0f} to {high:,.0f}")
    st.caption("Currency is as listed in the dataset (not confirmed). "
               "This is an estimate, typically about 17% off.")