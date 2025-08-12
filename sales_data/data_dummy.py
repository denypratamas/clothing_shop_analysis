import pandas as pd
import random as rd
from datetime import datetime

# Create some dummy product
products = [
    {"name" : "Kaos Oversize", "category" : "Kaos", "price" : "120000"},
    {"name" : "Jaket Pria", "category" : "Jaket", "price" : "250000"},
    {"name" : "Celana Kargo", "category" : "Celana", "price" : "180000"},
    {"name" : "Hoodie Kasual", "category" : "Hoodie", "price" : "220000"},
    {"name" : "Kemeja Flannel", "category" : "Kemeja", "price" : "150000"},
    {"name" : "T-Shirt Minimalis", "category" : "Kaos", "price" : "100000"},
    {"name" : "Sweater Crewneck", "category" : "Sweater", "price" : "210000"},
    {"name" : "Rompi Denim", "category" : "Rompi", "price" : "170000"},
    {"name" : "Kaos Polos", "category" : "Kaos", "price" : "90000"},
    {"name" : "Jaket Varsity", "category" : "Jaket", "price" : "260000"}
]

# Create a fake e-commerce name
platforms = ["Toko Merah", "Toko Biru"]
start_date = datetime(2025, 2, 1)
end_date = datetime(2025, 7, 31)

date_range = pd.date_range(start_date, end_date)

data = []
for date in date_range:
    for _ in range(rd.randint(3, 7)): # 3 to 7 transaction per day
        p = rd.choice(products)
        row = {
            "Date" : date,
            "Product Name" : p["name"],
            "Category" : p["category"],
            "Price" : p["price"],
            "Quantity Sold" : rd.randint(0, 10),
            "Platform" : rd.choice(platforms)
        }
        data.append(row)

df = pd.DataFrame(data)
df.to_csv("fashion_sales_dummy_data.csv", index=False)