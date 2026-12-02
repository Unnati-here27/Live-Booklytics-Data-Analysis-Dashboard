
import sqlite3

DB_NAME = "books.db"


def create_table():

    con = sqlite3.connect(DB_NAME)

    con.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT UNIQUE,
            price REAL,
            rating TEXT,
            availability TEXT
        )
    """)

    con.commit()
    con.close()

    print("Database and table created successfully!")


def save_books(books):

    con = sqlite3.connect(DB_NAME)

    query = """
        INSERT OR REPLACE INTO books
        (title, price, rating, availability)
        VALUES (?, ?, ?, ?)
    """

    data = [
        (
            book["title"],
            book["price"],
            book["rating"],
            book["availability"]
        )
        for book in books
    ]

    con.executemany(query, data)

    con.commit()
    con.close()

    print(len(books), "books saved in database!")
