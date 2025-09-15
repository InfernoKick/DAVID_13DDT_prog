import sqlite3
connection = sqlite3.connect("inventory.db")
cursor = connection.cursor()

### DATABASE ###
#-----------------------------------------------------------------------------------------#

### Function to add items from list ###
def add_item(conn, inventory):
    # Insert table statement 
    sql = '''INSERT INTO inventory (type, numb, filename, price, unlocked, equipped) VALUES(?,?,?,?,?,?)'''
    
    cur = conn.cursor()

    # Execute the INSERT statement
    cur.execute(sql, inventory)

    # Commit the changes
    conn.commit()



def create_table():
# List of items
 items = [("EARS", "1", "Spritesheet_Ears#1.png", "0", "UNLOCKED", "EQUIPPED"), 
         ("EARS", "2", "Spritesheet_Ears#2.png", "10", "LOCKED", "UNEQUIPPED"),
         ("EARS", "3", "Spritesheet_Ears#3.png", "30", "LOCKED", "UNEQUIPPED"),
         ("EARS", "4", "Spritesheet_Ears#4.png", "60", "LOCKED", "UNEQUIPPED"),
         
         ("EYES", "1", "Spritesheet_Eyes#1.png", "0", "UNLOCKED", "EQUIPPED"),
         ("EYES", "2", "Spritesheet_Eyes#2.png", "10", "LOCKED", "UNEQUIPPED"),
         ("EYES", "3", "Spritesheet_Eyes#3.png", "30", "LOCKED", "UNEQUIPPED"),
         ("EYES", "4", "Spritesheet_Eyes#4.png", "60", "LOCKED", "UNEQUIPPED"),

         ("BODY", "1", "Spritesheet_Torso#1.png", "0", "UNLOCKED", "EQUIPPED"),
         ("BODY", "2", "Spritesheet_Torso#2.png", "10", "LOCKED", "UNEQUIPPED"),
         ("BODY", "3", "Spritesheet_Torso#3.png", "30", "LOCKED", "UNEQUIPPED"),
         ("BODY", "4", "Spritesheet_Torso#4.png", "60", "LOCKED", "UNEQUIPPED"),

         ("LEGS", "1", "Spritesheet_Legs#1.png", "0", "UNLOCKED", "EQUIPPED"),
         ("LEGS", "2", "Spritesheet_Legs#2.png", "10", "LOCKED", "UNEQUIPPED"),
         ("LEGS", "3", "Spritesheet_Legs#3.png", "30", "LOCKED", "UNEQUIPPED"),
         ("LEGS", "4", "Spritesheet_Legs#4.png", "60", "LOCKED", "UNEQUIPPED"),
]


 # Creates the table "Inventory"
 cursor.execute("DROP TABLE IF EXISTS inventory")
 cursor.execute("""
 CREATE TABLE IF NOT EXISTS inventory(
               id INTEGER PRIMARY KEY, 
               type TEXT NOT NULL,
               numb INTEGER,
               filename TEXT NOT NULL,
               price INTEGER DEFAULT "0",
               unlocked TEXT NOT NULL DEFAULT "LOCKED",
               equipped TEXT NOT NULL DEFAULT "UNEQUIPPED");
               """)


 # Adds items to database
 for x in items:
   add_item(connection, x)
 connection.commit()
 connection.close()

#-----------------------------------------------------------------------------------------#
