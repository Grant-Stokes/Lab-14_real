"""
SELF-ASSESSMENT
1. Filling with the mean feels the most ambiguous, because it makes up a
   value nobody recorded. Before doing it on real data, I'd want to know
   why the values are missing.

2. Yes. I rewrote my comments so each one says why I made the choice,
   not just what the code does.

3. quantity_sold had a max of 9999. That fake value would have made
   revenue look much bigger than it really is.
"""

import pandas as pd

print("---Exercise 1---")

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())


# Data Quality Issues:
# 1. Unit Price is text, not a number, because of the "$" and commas.
# 2. Order Date is text, not a date, and some values are junk like "TBD".
# 3. Quantity Sold is a float, but it should be a whole number (int).
print("---Exercise 2---")

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(df.columns.tolist())

print("---Exercise 3---")

print("Shape before:", df.shape)
# The quantity_sold has only a few blanks so I filled them with the average. Dropping those rows would throw away good data in the other columns.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Every sale needs an order_id and an order_date. Without them we can't tell which order it was or when it happened, so I drop those rows
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)
print(df.isnull().sum())

print("---Exercise 4---")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates that became NaT:", df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "")
df["unit_price"] = df["unit_price"].str.replace(",", "")
df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

print("---Exercise 5---")

print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

print("---Exercise 6---")

print(df.describe())

# Suspicious Statistics:
# 1. The quantity_sold max is 9999, but the median is about 3. Why: 9999 is a placeholder someone typed, not a real order.
# 2. The unit_price and revenue have negative minimums which is about -1,775 for price. Why: these are returns, money paid back to customers.

df = df[df["quantity_sold"] != 9999]

print("Shape after dropping 9999 rows:", df.shape)

print("---Exercise 7---")

df.to_csv("data/clean_sales.csv", index=False)

check = pd.read_csv("data/clean_sales.csv")
print(check.info())  

check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(check.info())  
