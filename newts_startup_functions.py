import sqlite3
from tkinter import *
from tkinter import ttk
import linecache

conn = sqlite3.connect('accounts.db')
cursor = conn.cursor()

def update_user(username_entry, password_entry, username, password):
     username = username_entry.get()
     password = password_entry.get()
     cursor.execute("INSERT INTO accounts(username, password) VALUES (?, ?)", (username, password))
     conn.commit()
     print("New user added!")

def login(username_entry, password_entry):
     cursor.execute(f"SELECT username from accounts WHERE username='{username_entry}' AND Password = '{password_entry}';")
     if not cursor.fetchone():  
       print("Login failed")
     else:
       print("Welcome")