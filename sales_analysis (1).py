import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create charts folder automatically
os.makedirs("charts", exist_ok=True)

# Load dataset
data = pd.read_csv("SampleSuperstore.csv", encoding="latin1")

# Create grouped data
category_sales = data.groupby('Category')['Sales'].sum()
region_sales = data.groupby('Region')['Sales'].sum()
profit_category = data.groupby('Category')['Profit'].sum()
quantity_category = data.groupby('Category')['Quantity'].sum()

# Create Dashboard
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Chart 1: Sales by Category
category_sales.plot(kind='bar', ax=axes[0,0])
axes[0,0].set_title("Sales by Category")

# Chart 2: Sales by Region
region_sales.plot(kind='bar', ax=axes[0,1])
axes[0,1].set_title("Sales by Region")

# Chart 3: Profit Distribution
profit_category.plot(kind='pie', autopct='%1.1f%%', ax=axes[1,0])
axes[1,0].set_title("Profit Distribution")
axes[1,0].set_ylabel("")

# Chart 4: Quantity by Category
quantity_category.plot(kind='bar', ax=axes[1,1])
axes[1,1].set_title("Quantity Sold")

plt.tight_layout()

# Save dashboard
plt.savefig("charts/sales_dashboard.png")

plt.show()