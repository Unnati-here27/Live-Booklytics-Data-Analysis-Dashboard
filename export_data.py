
import sqlite3
import csv

con = sqlite3.connect("books.db")

query = """
SELECT
    id AS 'S. No.',
    title AS 'Book Name',
    price AS 'Price',
    rating AS 'Rating',
    availability AS 'Availability'
FROM books;
"""

cursor = con.execute(query)

with open("books_data.csv", "w", newline="", encoding="utf-8-sig") as file:

    writer = csv.writer(file)

    # Column headers
    writer.writerow([column[0] for column in cursor.description])

    # Database records
    writer.writerows(cursor.fetchall())

con.close()

print("Excel-compatible file created successfully!")
