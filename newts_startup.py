import sqlite3
from tkinter import *
from tkinter import ttk
import linecache


start = Tk()


#Connect or create a database
conn = sqlite3.connect('accounts.db')
cursor = conn.cursor()

#Creates a table
create_table = """
               
CREATE TABLE IF NOT EXISTS accounts(
               
    Username TEXT NOT NULL,
               
    Password TEXT NOT NULL
               
)
"""

cursor.execute(create_table)
conn.commit()

#Storing variables 
username_entry = StringVar()
username_entry.set("")
password_entry = StringVar()
password_entry.set("")           #Remember to open use string variables from entry boxes by using the .get() feature

username = ""
password = ""





#Functions
def update_user():
     global username_entry, password_entry, username, password
     username = username_entry.get()
     password = password_entry.get()
     cursor.execute("INSERT INTO accounts(username, password) VALUES (?, ?)", (username, password))
     conn.commit()
     print("New user added!")

def login():
     
     cursor.execute(f"SELECT username from accounts WHERE username='{username_entry}' AND Password = '{password_entry}';")
     if not cursor.fetchone():  
       print("Login failed")
     else:
       print("Welcome")

    

#App Layout


title_message = Label(start, text = "NEWTS", font = 40)
title_message.pack()

name_box = Entry(start, textvariable = username_entry)  #text = hardcoded text (e.g. text = "Hello")
name_box.pack()                                         #textvariable = using variables as text (e.g. textvariable = welcome_message)

password_box = Entry(start, textvariable = password_entry)
password_box.pack()

update_signup = Button(start, text = "Update Login Details", command = update_user)
update_signup.pack()

login_button = Button(start, text = "Click Here to Login", command = login)
login_button.pack() 

username_label = Label(start, text = "")
username_label.pack()


start.mainloop()
    

# Object orientated programming
# Using different files to store python functions
# Databases



