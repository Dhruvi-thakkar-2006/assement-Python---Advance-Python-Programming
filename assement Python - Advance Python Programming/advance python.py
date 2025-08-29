import datetime

class Member:
    def _init_(self, name, course, email):
        self.name = name
        self.course = course
        self.email = email

class Book:
    def _init_(self, title, author, genre, isbn, available=True):
        self.title = title
        self.author = author
        self.genre = genre
        self.isbn = isbn
        self.available = available

class BorrowTransaction:
    def _init_(self, member_id, book_id, borrow_date, return_date=None):
        self.member_id = member_id
        self.book_id = book_id
        self.borrow_date = borrow_date
        self.return_date = return_date

    def calculate_fine(self):
        if not self.return_date:
            return 0
        borrow_dt = datetime.datetime.strptime(self.borrow_date, "%d-%m-%Y")
        return_dt = datetime.datetime.strptime(self.return_date, "%d-%m-%Y")
        overdue_days = (return_dt - borrow_dt).days - 14  # 2 weeks free
        return max(0, overdue_days * 5)  # fine ₹5/day
import tkinter as tk
from tkinter import messagebox
from database import setup_database

def main_window():
    root = tk.Tk()
    root.title("LibraDesk - Digital Library")
    root.geometry("600x400")

    tk.Label(root, text="📚 LibraDesk - Library Management System", font=("Arial", 16)).pack(pady=20)

    tk.Button(root, text="👤 Manage Members", width=25).pack(pady=5)
    tk.Button(root, text="📖 Manage Books", width=25).pack(pady=5)
    tk.Button(root, text="🔄 Borrow / Return", width=25).pack(pady=5)
    tk.Button(root, text="💰 Fine & Invoice", width=25).pack(pady=5)
    tk.Button(root, text="🔍 Search & Reports", width=25).pack(pady=5)

    root.mainloop()

if __name__ == "_main_":
    setup_database()
    main_window()
import datetime

def generate_invoice(member_name, book_title, fine, return_date):
    filename = f"data/invoice_{member_name}_{book_title}.txt"
    with open(filename, "w") as f:
        f.write("=== Library Invoice ===\n")
        f.write(f"Member: {member_name}\n")
        f.write(f"Book: {book_title}\n")
        f.write(f"Return Date: {return_date}\n")
        f.write(f"Fine: ₹{fine}\n")
    return filename
import re

def search_books(books, keyword):
    pattern = re.compile(keyword, re.IGNORECASE)
    return [book for book in books if pattern.search(book.title) or 
                                      pattern.search(book.author) or 
                                      pattern.search(book.genre)]
class User:
    def _init_(self, username, role):
        self.username = username
        self.role = role

    def has_permission(self, action):
        if self.role == "Admin":
            return True
        elif self.role == "Librarian" and action in ["borrow", "return", "view_books"]:
            return True
        return False