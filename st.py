import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "Product": ["A", "B", "C"],
    "Sales": [150, 300, 450]
})

st.subheader("Edit the data")
edited_data = st.data_editor(df)

st.subheader("Edited result")
st.dataframe(edited_data)

col1, col2 = st.columns(2)
col1.header("Sales")
col2.header("Expenses")
col1.write(50000)
col2.write(30000)
