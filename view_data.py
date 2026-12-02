
import sqlite3

con = sqlite3.connect("books.db")

query = """
SELECT
    id,
    title,
    price,
    rating,
    availability
FROM books;
"""

result = con.execute(query)

# Column headings
print(f"{'S.No.':<8} {'Book Name':<45} {'Price':<12} {'Rating':<12} {'Availability'}")
print("-" * 110)

for row in result:
    print(f"{row[0]:<8} {row[1]:<45} {row[2]:<12.2f} {row[3]:<12} {row[4]}")

con.close()
