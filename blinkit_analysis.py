import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# Load Datasets
# =====================================
products = pd.read_csv("blinkit_products.csv")
orders = pd.read_csv("blinkit_order_items.csv")

# =====================================
# Merge Datasets
# =====================================
df = pd.merge(orders, products, on="product_id")

# =====================================
# Create Sales Column
# =====================================
df["sales"] = df["quantity"] * df["unit_price"]

# =====================================
# Dataset Preview
# =====================================
print("Merged Dataset Preview:")
print(df.head())

# =====================================
# Category-wise Sales
# =====================================
category_sales = (
    df.groupby("category")["sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 5))
category_sales.plot(kind="bar", color="red")

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# =====================================
# Demand Trends
# =====================================
demand_trends = (
    df.groupby("category")["quantity"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 5))

plt.plot(
    demand_trends.index,
    demand_trends.values,
    marker="o",
    color="blue",
    linewidth=2
)

plt.title("Demand Trends by Category")
plt.xlabel("Category")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()

# =====================================
# Product Ranking
# =====================================
product_ranking = (
    df.groupby("product_name")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Sales:")
print(product_ranking)

plt.figure(figsize=(10, 6))

product_ranking.plot(
    kind="barh",
    color="purple"
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product Name")

plt.tight_layout()
plt.show()

# =====================================
# Dashboard
# =====================================
fig, axes = plt.subplots(2, 2, figsize=(22, 14))

# Dashboard Title
fig.suptitle(
    "Blinkit Grocery Sales Dashboard",
    fontsize=22,
    fontweight="bold"
)

# Category-wise Sales
category_sales.plot(
    kind="bar",
    color="red",
    ax=axes[0, 0]
)
axes[0, 0].set_title("Category-wise Sales")
axes[0, 0].tick_params(axis='x', rotation=45, labelsize=8)

# Demand Trends
axes[0, 1].plot(
    demand_trends.index,
    demand_trends.values,
    marker="o",
    color="blue",
    linewidth=2
)
axes[0, 1].set_title("Demand Trends")
axes[0, 1].tick_params(axis='x', rotation=45, labelsize=8)

# Product Ranking
product_ranking.plot(
    kind="barh",
    color="purple",
    ax=axes[1, 0]
)
axes[1, 0].set_title("Top 10 Products")
axes[1, 0].tick_params(axis='y', labelsize=7)

# Sales Distribution
axes[1, 1].hist(
    df["sales"],
    bins=20,
    color="pink"
)
axes[1, 1].set_title("Sales Distribution")

# Spacing
plt.subplots_adjust(
    top=0.90,
    bottom=0.08,
    left=0.10,
    right=0.97,
    hspace=0.75,
    wspace=0.60
)

plt.show()

print("\nBlinkit Grocery Sales Analysis Completed Successfully!")
