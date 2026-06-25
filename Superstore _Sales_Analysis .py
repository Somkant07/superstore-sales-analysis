import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:\\Users\\SOMKANT\\OneDrive\\Attachments\\Desktop\\Superstore Sales Analysis\\Sample - Superstore.csv", encoding="latin1")

print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print(df.info())

# Year
df["Year"] = df["Order Date"].dt.year

# Month
df["Month"] = df["Order Date"].dt.month_name()

# Day
df["Day"] = df["Order Date"].dt.day_name()

# Shipping Days
df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days

print(df.head())

# Total Sales
print("Total Sales :", df["Sales"].sum())

# Total Profit
print("Total Profit :", df["Profit"].sum())

# Average Sales
print("Average Sales :", df["Sales"].mean())

# Average Profit
print("Average Profit :", df["Profit"].mean())

# Average Discount
print("Average Discount :", df["Discount"].mean())

# Highest Sales
print("Highest Sales :", df["Sales"].max())

# Lowest Sales
print("Lowest Sales :", df["Sales"].min())

# category wise sales
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print(category_sales)

category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)
print(category_profit)

category_profit.plot(kind="bar", color="green", title="Category Wise Profit")
plt.show()

# sub category wise sales
subcategory_sales = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False)
print(subcategory_sales)

subcategory_sales.plot(kind="bar", color="blue", title="Sub-Category Wise Sales")
plt.show()

# region wise sales
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print(region_sales)

region_sales.plot(kind="bar", color="orange", title="Region Wise Sales")
plt.show()

# State wise sales
state_sales = df.groupby("State")["Sales"].sum().sort_values(ascending=False)
print(state_sales)

state_sales.plot(kind="bar", color="purple", title="State Wise Sales")
plt.show()

# City wise sales
city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False)
print(city_sales.head(10))

city_sales.head(10).plot(kind="bar", color="brown", title="Top 10 City Wise Sales")
plt.show()

# Customer wise sales
customer_sales = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False)
print(customer_sales.head(10))

customer_sales.head(10).plot(kind="bar", color="cyan", title="Top 10 Customer Wise Sales")
plt.show()

# Product wise sales
product_sales = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False)
print(product_sales.head(10))

product_sales.head(10).plot(kind="bar", color="magenta", title="Top 10 Product Wise Sales")
plt.show()

# Segment wise sales
segment_sales = df.groupby("Segment")["Sales"].sum().sort_values(ascending=False)
print(segment_sales)

segment_sales.plot(kind="pie", color="yellow", autopct="%1.1f%%", title="Segment Wise Sales")
plt.show()

# Ship Mode wise sales
shipmode_sales = df.groupby("Ship Mode")["Sales"].sum().sort_values(ascending=False)
print(shipmode_sales)

shipmode_sales.plot(kind="pie", color="cyan", autopct="%1.1f%%", title="Ship Mode Wise Sales")
plt.show()

# Monthly Sales Trend
monthly_sales = df.groupby("Month")["Sales"].sum().sort_values(ascending=False)
print(monthly_sales)

monthly_sales.plot(marker="o", kind="line", color="red", title="Monthly Sales Trend")
plt.show()

# Yearly Sales
yearly_sales = df.groupby("Year")["Sales"].sum().sort_values(ascending=False)
print(yearly_sales)

yearly_sales.plot(kind="line", color="green", title="Yearly Sales Trend")
plt.show()

# Discount 

discount_sales = df.groupby("Discount")["Sales"].sum().sort_values(ascending=False)
print(discount_sales)

discount_sales.plot(kind="bar", color="orange", title="Discount Wise Sales")
plt.show()

# shipping days wise sales

shipping_days_sales = df.groupby("Shipping Days")["Sales"].sum().sort_values(ascending=False)
print(shipping_days_sales)

shipping_days_sales.plot(kind="bar", color="blue", title="Shipping Days Wise Sales")
plt.show()

print(np.mean(df["Sales"]))

print(np.median(df["Sales"]))

print(np.std(df["Sales"]))

print(np.percentile(df["Sales"],95))