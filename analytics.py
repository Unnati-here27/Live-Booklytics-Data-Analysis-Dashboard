
import sqlite3
import pandas as pd

# Connect to SQLite database
con = sqlite3.connect("books.db")

# Read SQL data into Pandas DataFrame
df = pd.read_sql_query("SELECT * FROM books", con)

con.close()

# 1. Total books
print("\nTOTAL BOOKS:")
print(len(df))

# 2. Average price
print("\nAVERAGE PRICE:")
print(df["price"].mean())

# 3. Highest price
print("\nMOST EXPENSIVE BOOK:")
print(df.loc[df["price"].idxmax(), ["title", "price"]])

# 4. Lowest price
print("\nCHEAPEST BOOK:")
print(df.loc[df["price"].idxmin(), ["title", "price"]])

# 5. Rating analysis
print("\nRATING DISTRIBUTION:")
print(df["rating"].value_counts())

# 6. Availability analysis
print("\nAVAILABILITY:")
print(df["availability"].value_counts())

# 7. Top 5 expensive books
print("\nTOP 5 EXPENSIVE BOOKS:")
print(df.nlargest(5, "price")[["title", "price", "rating"]].to_string(index=False))

# 8. Save analysis data
df.to_csv("analyzed_books.csv", index=False)

print("\nAnalysis completed successfully!")
