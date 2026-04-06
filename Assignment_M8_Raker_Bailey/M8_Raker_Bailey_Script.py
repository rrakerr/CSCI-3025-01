"""
M8_Raker_Bailey_Script

This module is to demonstrate the use of an excel data set to be used in data analysis with the 
pandas library. An excel data set (sales_data.xlsx) is loaded into a pandas DataFrame and processed
through several steps that include the data cleaning, filtering, grouping, statistical analysis,
and visualization. This program will explore the sales trends across different regions and products
to find the following:
    - Total and average sales across the dataset
    - Sales by product and region
    - Sales over time

"""



import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Get directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Build full path to excel file
file_path = os.path.join(script_dir, "sales_data.xlsx")

# Load Excel file data set
df = pd.read_excel(file_path)

print("Initial Data: ")
print(df.head())

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], errors ="coerce")

# Handle missing values by filling with sales mean
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Remove duplicate data
df = df.drop_duplicates()

# Print a message that the file has been cleaned
print("\nCleaned Data: ")
print(df)

# Filter by East region
east_sales = df[df["Region"]== "East"]

# Group total sales by product
sales_by_product = df.groupby("Product")["Sales"].sum()

# Group average sales by region
avg_sales_by_region = df.groupby("Region")["Sales"].mean()

print("\nSales By Product: ")
print(sales_by_product)

print("\nAverage Sales By Region:")
print(avg_sales_by_region)

# Calculate total sales
total_sales = df["Sales"].sum()

# Calculate the average sales
avg_sales = df["Sales"].mean()

# Print summary header
print("\nStatistic Summary: ")

# Print the total sales
print("Total Sales: " , total_sales)

#Print the average sales
print("Average Sales: ", avg_sales)

# Visualize the data using a bar chart
plt.figure()
sales_by_product.plot(kind="bar")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation = 45)
plt.show()

# Visualize the data using a line chart
sales_over_time = df.groupby("Date")["Sales"].sum()

plt.figure()
sales_over_time.plot(kind="line")
plt.title("Sales over Time")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.show()