import pygame
from tkinter import *
import linecache
import sqlite3
import button


connection = sqlite3.connect("inventory_test.db")
cursor = connection.cursor()


### Function to add items from list ###
def add_item(conn, inventory):
    # insert table statement
    sql = '''INSERT INTO inventory_test (type, filename, price, unlocked, equipped) VALUES(?,?,?,?,?)'''
    
    cur = conn.cursor()

    # execute the INSERT statement
    cur.execute(sql, inventory)

    # commit the changes
    conn.commit()


### Lists of Items ###
items = [("SNEAKERS", "Spritesheet_Legs#1", "20", "LOCKED", "UNEQUIPPED")]



cursor.execute("DROP TABLE IF EXISTS inventory_test")
cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory_test(
               id INTEGER PRIMARY KEY, 
               type TEXT NOT NULL,
               filename TEXT NOT NULL,
               price INTEGER DEFAULT "free",
               unlocked TEXT NOT NULL DEFAULT "LOCKED",
               equipped TEXT NOT NULL DEFAULT "UNEQUIPPED");
               """)



for x in items:
  add_item(connection, x)

cursor.execute("SELECT * FROM inventory_test")
print(str(cursor.fetchall()).strip('C[](){}'))










def buy_item(item_name, price):

 ### Getting price from file  
 with open('stats.txt', 'r') as file:
           data = file.readlines()
 if linecache.getline("stats.txt", 1) != 0 and linecache.getline("stats.txt", 1) != int():
               data[0] = "0"
               with open('stats.txt', 'w') as file:
                  file.writelines(data)
 data[0] = (int((linecache.getline("stats.txt", 1)).strip('[]\n')))
 current_cash = data[0]
 print(current_cash)

 ### Code for purchasing items
 if current_cash < price:
        print("Sorry, but you cannot afford the item")
 if current_cash >= price:
        response = input("These {} will cost {}$\nYou currently have {} currency\nDo you want to buy this item?".format(item_name[0], price, current_cash)) 
        if response == "Y":
                data[0] = (int((linecache.getline("stats.txt", 1)).strip('[]\n')) - price)
                item_amount = int(item_name[1])
                item_name[1] = item_amount + 1
        if response == "N":
               print("Purchase canceled\n")

 data[0] = str(data[0]) + "\n"
 with open('stats.txt', 'w') as file:
    file.writelines(data)

 return item_name


#pygame.init()
#win = pygame.display.set_mode(500,500) 

#def shopwindow():
#    window = Tk()



#run = True


