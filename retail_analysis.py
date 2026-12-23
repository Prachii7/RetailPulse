# RetailPulse - Retail Sales Data Analysis

# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"D:\ducatstatistic_video\statistic\PANDAS\Project\retail_sales.csv.csv",
    encoding="latin1" #It allows Pandas to decode characters that are not supported by the default UTF-8 decoder.
)

# Display first five records
print("\nFirst Five Records:")
print(df.head())

# Display last five records
print("\nLast Five Records:")
print(df.tail())

# Check dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Dataset information
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())


# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())


# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())


# Check unique values in categorical columns

print("\nUnique Categories:")
print(df['Category'].unique())

print("\nUnique Regions:")
print(df['Region'].unique())

print("\nUnique Customer Segments:")
print(df['Segment'].unique())


# Convert date columns into datetime format

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print("\nUpdated Data Types:")
print(df[['Order Date', 'Ship Date']].dtypes)


#Check missing values again
print("\nMissing Values:")
print(df.isnull().sum())


# Remove duplicate rows
df = df.drop_duplicates()
print("\nDataset Shape After Removing Duplicates:")
print(df.shape)


#Check the cleaned dataset
print("\nUpdated Dataset Information:")
df.info()


# Step 4: Statistical Analysis using NumPy

print("\n========== SALES ANALYSIS ==========")

total_sales = np.sum(df['Sales'])
average_sales = np.mean(df['Sales'])
median_sales = np.median(df['Sales'])
maximum_sales = np.max(df['Sales'])
minimum_sales = np.min(df['Sales'])
sales_std = np.std(df['Sales'])

print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("Median Sales:", median_sales)
print("Maximum Sales:", maximum_sales)
print("Minimum Sales:", minimum_sales)
print("Sales Standard Deviation:", sales_std)


print("\n========== PROFIT ANALYSIS ==========")

total_profit = np.sum(df['Profit'])
average_profit = np.mean(df['Profit'])
maximum_profit = np.max(df['Profit'])
minimum_profit = np.min(df['Profit'])

print("Total Profit:", total_profit)
print("Average Profit:", average_profit)
print("Maximum Profit:", maximum_profit)
print("Minimum Profit:", minimum_profit)


# Step 5: Category-wise Sales Analysis

print("\n========== CATEGORY-WISE SALES ANALYSIS ==========")

category_sales = df.groupby('Category')['Sales'].sum()

print("\nTotal Sales by Category:")
print(category_sales)


print("\n========== CATEGORY-WISE PROFIT ANALYSIS ==========")

category_profit = df.groupby('Category')['Profit'].sum()

print("\nTotal Profit by Category:")
print(category_profit)


# Find category with highest sales
highest_sales_category = category_sales.idxmax()

print("\nCategory with Highest Sales:", highest_sales_category)


# Find category with highest profit
highest_profit_category = category_profit.idxmax()

print("Category with Highest Profit:", highest_profit_category)


# Step 6: Region-wise Sales and Profit Analysis

print("\n========== REGION-WISE SALES ANALYSIS ==========")

region_sales = df.groupby('Region')['Sales'].sum()

print("\nTotal Sales by Region:")
print(region_sales)


print("\n========== REGION-WISE PROFIT ANALYSIS ==========")

region_profit = df.groupby('Region')['Profit'].sum()

print("\nTotal Profit by Region:")
print(region_profit)


# Region with highest sales
best_sales_region = region_sales.idxmax()

print("\nRegion with Highest Sales:", best_sales_region)


# Region with highest profit
best_profit_region = region_profit.idxmax()

print("Region with Highest Profit:", best_profit_region)



# Step 7: Monthly Sales Analysis

print("\n========== MONTHLY SALES ANALYSIS ==========")

# Extract year and month from Order Date
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

# Group sales by year and month
monthly_sales = df.groupby(['Year', 'Month'])['Sales'].sum()

print("\nMonthly Sales:")
print(monthly_sales)


# Find month with highest sales
highest_month = monthly_sales.idxmax()

print("\nMonth with Highest Sales:", highest_month)
print("Highest Monthly Sales:", monthly_sales.max())


# Find month with lowest sales
lowest_month = monthly_sales.idxmin()

print("\nMonth with Lowest Sales:", lowest_month)
print("Lowest Monthly Sales:", monthly_sales.min())


# Step 8: Category-wise Sales Visualization

plt.figure(figsize=(8, 5))

category_sales.plot(kind='bar')

plt.title('Category-wise Sales Analysis')
plt.xlabel('Product Category')
plt.ylabel('Total Sales')
plt.xticks(rotation=0)
plt.tight_layout()

plt.show()


# Step 9: Region-wise Sales Visualization

plt.figure(figsize=(8, 5))

region_sales.plot(kind='bar')

plt.title('Region-wise Sales Analysis')
plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.xticks(rotation=0)
plt.tight_layout()

plt.show()


# Step 10: Monthly Sales Trend Visualization

monthly_sales.plot(kind='line', figsize=(12, 5), marker='o')

plt.title('Monthly Sales Trend')
plt.xlabel('Year and Month')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.show()

# Step 11: Category-wise Profit Visualization

plt.figure(figsize=(8, 5))

category_profit.plot(kind='bar')

plt.title('Category-wise Profit Analysis')
plt.xlabel('Product Category')
plt.ylabel('Total Profit')
plt.xticks(rotation=0)
plt.tight_layout()

plt.show()


# Step 12: Top 10 Best-Selling Products

print("\n========== TOP 10 BEST-SELLING PRODUCTS ==========")

top_products = df.groupby('Product Name')['Sales'].sum()

top_10_products = top_products.sort_values(ascending=False).head(10)

print("\nTop 10 Products by Sales:")
print(top_10_products)


# Visualize Top 10 Products

plt.figure(figsize=(12, 6))

top_10_products.plot(kind='bar')

plt.title('Top 10 Best-Selling Products')
plt.xlabel('Product Name')
plt.ylabel('Total Sales')
plt.xticks(rotation=75, ha='right')
plt.tight_layout()

plt.show()


# Step 13: Top 10 Customers by Sales

print("\n========== TOP 10 CUSTOMERS ==========")

customer_sales = df.groupby('Customer Name')['Sales'].sum()

top_10_customers = customer_sales.sort_values(
    ascending=False
).head(10)

print("\nTop 10 Customers by Sales:")
print(top_10_customers)


# Visualize Top 10 Customers

plt.figure(figsize=(12, 6))

top_10_customers.plot(kind='bar')

plt.title('Top 10 Customers by Sales')
plt.xlabel('Customer Name')
plt.ylabel('Total Sales')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

plt.show()


# Step 14: Final Project Summary

print("\n========== RETAILPULSE PROJECT SUMMARY ==========")

print("\n1. Overall Business Performance")
print("Total Sales:", round(df['Sales'].sum(), 2))
print("Total Profit:", round(df['Profit'].sum(), 2))
print("Total Orders:", df['Order ID'].nunique())
print("Total Customers:", df['Customer ID'].nunique())

print("\n2. Category Performance")
print("Highest Sales Category:", category_sales.idxmax())
print("Highest Profit Category:", category_profit.idxmax())

print("\n3. Regional Performance")
print("Best Sales Region:", region_sales.idxmax())
print("Best Profit Region:", region_profit.idxmax())

print("\n4. Product Performance")
print("Top Selling Product:", top_products.idxmax())

print("\n5. Customer Performance")
print("Top Customer:", customer_sales.idxmax())

print("\n========== PROJECT COMPLETED ==========")


# Step 15: Export Cleaned Dataset

output_path = r"D:\ducatstatistic_video\statistic\PANDAS\Project\retail_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset exported successfully!")
print("File saved at:", output_path)