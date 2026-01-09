import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Load sales data
# -----------------------------
data = {
    "Month": [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ],
    "Sales": [25000, 28000, 32000, 30000, 35000, 40000,
              42000, 39000, 36000, 45000, 48000, 52000]
}

df = pd.DataFrame(data)
print("Sales Data:")
print(df)

# -----------------------------
# Calculate total sales per month
# -----------------------------
monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales Summary:")
print(monthly_sales)

# -----------------------------
# Identify best & worst month
# -----------------------------
best_month = monthly_sales.idxmax()
worst_month = monthly_sales.idxmin()

print("\nBest Month:", best_month, "-", monthly_sales.max())
print("Worst Month:", worst_month, "-", monthly_sales.min())

# -----------------------------
# Plot monthly sales trend
# -----------------------------
plt.figure()
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()