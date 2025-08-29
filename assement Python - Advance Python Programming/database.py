import sqlite3

def get_connection():
    return sqlite3.connect("library.db")

def setup_database():
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("""CREATE TABLE IF NOT EXISTS members (
        member_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, course TEXT, email TEXT
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS books (
        book_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT, author TEXT, genre TEXT, isbn TEXT, available INTEGER
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS borrow (
        borrow_id INTEGER PRIMARY KEY AUTOINCREMENT,
        member_id INTEGER, book_id INTEGER, borrow_date TEXT, return_date TEXT, returned INTEGER
    )""")

    conn.commit()
    conn.close()