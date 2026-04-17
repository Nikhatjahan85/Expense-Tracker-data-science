import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("🚀 Starting Expense Tracker Simulation...")

# Create folders if not exist
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# -------------------------------
# 1. Create Synthetic Dataset
# -------------------------------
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

print("\n📊 Dataset Preview:")
print(df.head())

df.to_csv("data/expenses.csv", index=False)

# -------------------------------
# 2. Data Cleaning
# -------------------------------
df['Date'] = pd.to_datetime(df['Date'])
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

df['Month'] = df['Date'].dt.month
df['Weekday'] = df['Date'].dt.day_name()

# -------------------------------
# 3. Analysis
# -------------------------------
expense_df = df[df['Type'] == 'Expense']

category_sum = expense_df.groupby("Category")["Amount"].sum()
monthly_sum = expense_df.groupby("Month")["Amount"].sum()

print("\n💰 Category-wise Spending:")
print(category_sum)

# -------------------------------
# 4. Visualization
# -------------------------------
sns.set()

# Bar Chart
plt.figure(figsize=(8,4))
category_sum.plot(kind='bar')
plt.title("Category-wise Spending")
plt.savefig("outputs/category.png")
plt.show()

# Pie Chart
plt.figure(figsize=(6,6))
category_sum.plot(kind='pie', autopct='%1.1f%%')
plt.title("Expense Distribution")
plt.savefig("outputs/pie.png")
plt.show()

# Line Chart
plt.figure(figsize=(8,4))
monthly_sum.plot(marker='o')
plt.title("Monthly Expense Trend")
plt.savefig("outputs/monthly.png")
plt.show()

# -------------------------------
# 5. Insights
# -------------------------------
print("\n📈 Insights:")
print("Highest Spending Category:", category_sum.idxmax())
print("Total Spending: ₹", category_sum.sum())

# Overspending detection
avg_spending = category_sum.mean()
print("\n⚠️ Overspending Categories:")
for cat, val in category_sum.items():
    if val > avg_spending:
        print(f"{cat} is above average spending")

print("\n✅ Simulation Completed!")


