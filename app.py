%%writefile app.py
import streamlit as st
import pandas as pd

st.title("Simple Sales Dashboard")
st.write("View monthly sales performance.")

months = ["January", "February", "March", "April"]
sales = {"Month": months, "Sales": [1200, 1500, 900, 2000]}
df = pd.DataFrame(sales)

month = st.selectbox("Select a Month", months)
st.metric("Monthly Sales", df[df["Month"] == month]["Sales"].values[0])

st.subheader("Monthly Sales Overview")
st.bar_chart(df.set_index("Month"))
