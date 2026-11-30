import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_option_menu import option_menu
import numpy as np
df = pd.DataFrame({
    "Product": ["A", "B", "C"],
    "Sales": [150, 300, 450]
})

st.subheader("Edit the data")
edited_data = st.data_editor(df)

st.subheader("Edited result")
st.dataframe(edited_data)

col1, col2 = st.columns(2)
col1.metric("Sales", 50000)
col2.metric("Expenses", 30000)

tab1, tab2, tab3 = st.tabs([
    "Sales Data",
    "Customer Insights",
    "Market Trends"
])
with tab1:
      st.write({
        "Q1": 1.2,
        "Q2": 1.5,
        "Q3": 1.3,
        "Q4": 1.6
    })

with tab2:
     st.write("Good product quality")
     st.write("Bad product quality")
     st.write("Good outlook")

with st.expander("More Information"):
    st.write("Data collected via surveys and reports.")

placeholder = st.empty()

placeholder.write("Loading data...")
placeholder.write("Data loading complete!")

revenue = {
    "Q1": 1.2,
    "Q2": 1.5,
    "Q3": 1.3,
    "Q4": 1.6
}
selected_quarter = st.selectbox("Select a quarter", 
["Q1", "Q2", "Q3", "Q4"])
st.write(f"Revenue: ${revenue[selected_quarter]}M")

st.bar_chart({
    "Revenue (in M$)": [1.2, 1.5, 1.3, 1.6]
})




if st.button("Show Motivation"):
   st.success("Keep pushing for growth!")

sales_data = [200, 350, 300, 450]
st.area_chart(sales_data)

df = pd.DataFrame({
    "Sales": [200, 350, 500],
    "Customers": [10, 20, 30]
})
st.scatter_chart(df, x="Customers", y="Sales")

fig, ax = plt.subplots()

ax.plot(
    df["Customers"],
    df["Sales"],
    marker="o",
    label="Sales"
)

ax.set_title("Sales by Customers")
ax.set_xlabel("Customers")
ax.set_ylabel("Sales")
ax.legend()

st.pyplot(fig)

df = pd.DataFrame({
    "Sales": [200, 350, 500],
    "Customers": [10, 20, 30]
})
total_sales = df["Sales"].sum()
st.metric("Total Sales", total_sales)

st.sidebar.header("Filters")
st.sidebar.write("Hello")
with st.sidebar:
    selected = option_menu(
    menu_title="Menu",
    options=["Home", "About", "Contact"],
    icons=["1-circle-fill", "2-circle-fill", "3-circle-fill"],
    menu_icon="emoji-smile-fill",
    default_index=0)
if selected == "Home":
    st.title(f"Welcome to the {selected} page.")

if selected == "About":
    st.title(f"Welcome to the {selected} page.")

if selected == "Contact":
    st.title(f"Welcome to the {selected} page.")







months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales = np.random.randint(5000, 20000, 12)
expenses = np.random.randint(3000, 15000, 12)
df = pd.DataFrame({"Months": months,
					"Sales": sales, 
					"Expenses": expenses})
st.dataframe(df)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales = np.random.randint(5000, 20000, 12)
expenses = np.random.randint(3000, 15000, 12)
df = pd.DataFrame({"Months": months,
					"Sales": sales, 
					"Expenses": expenses})
st.dataframe(df)

st.sidebar
with st.sidebar:
    selected_months = st.multiselect("Select Months", months)
    filtered_data = df[df["Months"].isin(selected_months)]
st.dataframe(filtered_data)
