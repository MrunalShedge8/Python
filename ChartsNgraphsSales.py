import pandas as pd
import matplotlib.pyplot as plt

# Read sales dataset
df=pd.read_csv("sales.csv")
print(df.head)

# Create revenue column
df["Revenue"]=df["Quantity"]*df["Price"]

# # Barchart- category wise revenue
# cat_revenue=df.groupby("Category")["Revenue"].sum()
# print(cat_revenue)

# # Visulization
# cat_revenue.plot(
#     kind="bar",
#     color="skyblue",
#     edgecolor="black"
# )
# plt.title("Category wise revenue")
# plt.xlabel("Category")
# plt.ylabel("Revenue")
# # for tilting the texts in bar graph:
# plt.xticks(rotation=30)
# plt.show()

# Pie chart- category wise quantity sold
# cat_qty=df.groupby("Category")["Quantity"].sum()
# plt.pie(
#     cat_qty,
#     labels=cat_qty.index,
#     autopct="%1.11f%%",
#     startangle=90
# )
# plt.title("Category wise quantity sold")
# plt.show()

# Histogram: Product price distribution
# plt.hist(
#     df["Price"],
#     bins=6,
#     color="orange",
#     edgecolor="green"
# )
# plt.title("Distribution of product price")
# plt.xlabel("Product Price")
# plt.ylabel("No. of products")
# plt.show()

# Scatter plot-Quantity vs Revenue
# plt.scatter(
#     df["Quantity"],
#     df["Revenue"],
#     color="green",
#     s=80
# )

# plt.title("Quantity vs Revenue")
# plt.xlabel("Quantity")
# plt.ylabel("Revenue")
# plt.grid(True)
# plt.show()

# Line plot: Revenue by order
# plt.plot(
#     df["OrderID"],
#     df["Revenue"],
#     color="orange",
#     marker="*"
# )

# plt.title("Revenue across orders")
# plt.xlabel("OrderID")
# plt.ylabel("Revenue")
# plt.grid(True)
# plt.show()

