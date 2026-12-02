
import pandas as pd
import os

# Create data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

# 1. Sales Dataset
sales = pd.DataFrame([
    [1, 101, 1, 1, "2026-01-05", 50000, 2],
    [2, 102, 2, 2, "2026-01-10", 75000, 3],
    [3, 103, 3, 3, "2026-02-02", 30000, 1],
    [4, 104, 4, 1, "2026-02-15", 90000, 4],
    [5, 105, 5, 4, "2026-03-01", 45000, 2],
    [6, 106, 1, 2, "2026-03-12", 60000, 3],
    [7, 107, 2, 3, "2026-04-05", 120000, 5],
    [8, 108, 3, 4, "2026-04-18", 25000, 1],
    [9, 109, 4, 1, "2026-05-10", 80000, 3],
    [10, 110, 5, 2, "2026-05-20", 95000, 4]
], columns=[
    "sale_id", "order_id", "customer_id", "product_id",
    "sale_date", "amount", "quantity"
])

# 2. Products Dataset
products = pd.DataFrame([
    [1, "Laptop", "Electronics", 60000, 50],
    [2, "Smartphone", "Electronics", 30000, 100],
    [3, "Headphones", "Accessories", 2000, 200],
    [4, "Office Chair", "Furniture", 8000, 40],
    [5, "Keyboard", "Accessories", 1500, 150]
], columns=[
    "product_id", "product_name", "category", "price", "stock"
])

# 3. Customers Dataset
customers = pd.DataFrame([
    [1, "Rahul", "Hyderabad", "2025-01-10"],
    [2, "Priya", "Bangalore", "2025-02-15"],
    [3, "Arjun", "Chennai", "2025-03-20"],
    [4, "Sneha", "Mumbai", "2025-04-05"],
    [5, "Kiran", "Vijayawada", "2025-05-12"]
], columns=[
    "customer_id", "customer_name", "city", "join_date"
])

# 4. Employees Dataset
employees = pd.DataFrame([
    [101, "Amit", "Sales", 45000, "Hyderabad"],
    [102, "Neha", "HR", 50000, "Bangalore"],
    [103, "Ravi", "IT", 65000, "Chennai"],
    [104, "Divya", "Finance", 55000, "Mumbai"],
    [105, "Suresh", "Sales", 48000, "Hyderabad"]
], columns=[
    "employee_id", "employee_name", "department",
    "salary", "city"
])

# 5. Finance Dataset
finance = pd.DataFrame([
    [1, "2026-01-31", "Revenue", 50000],
    [2, "2026-01-31", "Expense", 20000],
    [3, "2026-02-28", "Revenue", 75000],
    [4, "2026-02-28", "Expense", 30000],
    [5, "2026-03-31", "Revenue", 90000],
    [6, "2026-03-31", "Expense", 40000]
], columns=[
    "finance_id", "date", "transaction_type", "amount"
])

# Save all datasets as CSV files
sales.to_csv("data/sales.csv", index=False)
products.to_csv("data/products.csv", index=False)
customers.to_csv("data/customers.csv", index=False)
employees.to_csv("data/employees.csv", index=False)
finance.to_csv("data/finance.csv", index=False)

print("All datasets created successfully!")
print("1. sales.csv")
print("2. products.csv")
print("3. customers.csv")
print("4. employees.csv")
print("5. finance.csv")
