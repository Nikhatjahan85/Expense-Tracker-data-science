import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="Expense Tracker", layout="wide")

st.title("💰 Expense Tracker Dashboard")

# -------------------------------
# Create folders
# -------------------------------
os.makedirs("data", exist_ok=True)

# -------------------------------
# Generate Synthetic Data
# -------------------------------
@st.cache_data
def generate_data():
    np.random.seed(42)
    
    dates = pd.date_range(start="2024-01-01", periods=200)
    categories = ["Food", "Travel", "Rent", "Shopping", "Bills", "Entertainment"]
    types = ["Expense", "Income"]

    data = {
        "Date": np.random.choice(dates, 200),
        "Category": np.random.choice(categories, 200),
        "Amount": np.random.randint(100, 5000, 200),
        "Type": np.random.choice(types, 200, p=[0.8, 0.2])
    }

    df = pd.DataFrame(data)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.month
    df['Weekday'] = df['Date'].dt.day_name()

    return df

df = generate_data()

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("🔍 Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

type_filter = st.sidebar.selectbox(
    "Transaction Type",
    ["All", "Expense", "Income"]
)

# Apply filters
filtered_df = df[df['Category'].isin(category_filter)]

if type_filter != "All":
    filtered_df = filtered_df[filtered_df['Type'] == type_filter]

# -------------------------------
# Show Data
# -------------------------------
if st.checkbox("Show Raw Data"):
    st.dataframe(filtered_df)

# -------------------------------
# Metrics
# -------------------------------
st.subheader("📊 Key Metrics")

total_spending = filtered_df[filtered_df['Type']=="Expense"]['Amount'].sum()
total_income = filtered_df[filtered_df['Type']=="Income"]['Amount'].sum()

col1, col2 = st.columns(2)
col1.metric("Total Expense", f"₹{total_spending}")
col2.metric("Total Income", f"₹{total_income}")

# -------------------------------
# Category Analysis
# -------------------------------
st.subheader("📊 Category-wise Spending")

expense_df = filtered_df[filtered_df['Type'] == 'Expense']
category_sum = expense_df.groupby("Category")["Amount"].sum()

st.bar_chart(category_sum)

# -------------------------------
# Monthly Trend
# -------------------------------
st.subheader("📈 Monthly Trend")

monthly_sum = expense_df.groupby("Month")["Amount"].sum()

st.line_chart(monthly_sum)

# -------------------------------
# Pie Chart
# -------------------------------
st.subheader("🥧 Expense Distribution")

fig, ax = plt.subplots()
ax.pie(category_sum, labels=category_sum.index, autopct='%1.1f%%')
ax.axis('equal')

st.pyplot(fig)

# -------------------------------
# Insights
# -------------------------------
st.subheader("📌 Insights")

if not category_sum.empty:
    highest = category_sum.idxmax()
    total = category_sum.sum()
    avg = category_sum.mean()

    st.write(f"🔝 Highest Spending Category: **{highest}**")
    st.write(f"💰 Total Spending: **₹{total}**")

    st.write("⚠️ Overspending Categories:")
    for cat, val in category_sum.items():
        if val > avg:
            st.write(f"➡️ {cat}")

st.success("✅ Simulation Running Successfully!")


