import sqlite3
import pygame
import button
from tkinter import *
import spritesheet


pygame.init()
win = pygame.display.set_mode((330,240))
run = True




def get_values(select, column, equals):
  cursor.execute(f"SELECT {select} FROM inventory_test WHERE {column} = ?", (equals,))
  values = (str(cursor.fetchall()).strip("'()[],)"))
  return values

def get_self(select, type, numb):
   cursor.execute(f"SELECT {select} FROM inventory_test WHERE type = ? AND numb = ?", (type, numb,))
   values = (str(cursor.fetchall()).strip("'()[],)"))
   return values

def get_item(type):
   cursor.execute("SELECT filename FROM inventory_test WHERE equipped = ? AND type = ?", ("EQUIPPED", type,))
   values = (str(cursor.fetchall()).strip("'()[],)"))
   return values

def get_image(image, frame, width, height, colour):
		image = pygame.Surface((width, height)).convert_alpha()
		image.blit(image, (0, 0), ((frame * width), 0, width, height))
		image.set_colorkey(colour)
		return image

def get_cash(cursor, select, tablename, column, equals):
  cursor.execute(f"SELECT {select} FROM {tablename} WHERE {column} = ?", (equals,))
  values = (str(cursor.fetchall()).strip("'()[],)"))
  return values



##### FUNCTIONS FOR CREATING PRICETAGS #####
#-----------------------------------------#
def get_price(type, numb, x, y):
   cost = create_item(type, numb).price
   pricetag((0,0,0), (255,255,255), cost, x, y) 

def pricetag(text_colour, back_colour, price, x, y):
    font = pygame.font.Font('TVRUHH_SMOL.ttf', 10)
    text = font.render((price), True, text_colour, back_colour)
    win.blit(text, (x, y))

# ----------------------------------------#


#### FUNCTION TO CREATE ITEM TAG FOR UNLOCKED ITEMS ####
#------------------------------------------------------#
def check_equipped(type, numb, x, y):
   font = pygame.font.Font('TVRUHH_SMOL.ttf', 10)
   if create_item(type, numb).equipped == "EQUIPPED":
      text = font.render("Equipped!", True, (255,255,255), (0,0,0))
   else:
      text = font.render(("Unequipped"), True, (0,0,0), (255,255,255))
   win.blit(text, (x, y))
#------------------------------------------------------#
      




#### SHOPITEM CLASS ####
#-----------------------------------------------------------------------------------------#

 # Create shop item
class Shopitem:
   def __init__(self, type, numb):
      self.type = type
      self.numb = numb
      self.id = get_self("id", self.type, self.numb)
      self.filename = get_self("filename", self.type, self.numb)
      self.price = get_self("price", self.type, self.numb)
      self.unlocked = get_self("unlocked", self.type, self.numb)
      self.equipped = get_self("equipped", self.type, self.numb)


 # Placing images onto application
   def pasting_image(self, x, y):

      # Getting image
      image = pygame.image.load(self.filename).convert_alpha()
      
      # Checking if image is unlocked
      if self.unlocked == "LOCKED":
         image.fill((125,125,125), special_flags= pygame.BLEND_MIN)

      # Checking if image is currenlty equipped
      if self.equipped == "EQUIPPED":
         image.fill((179,235,242), special_flags = pygame.BLEND_MIN)

       # Selecting idle images from spritesheets
      image = spritesheet.SpriteSheet(image)
      image = spritesheet.SpriteSheet.get_image(image, 0, 50, 50, (255,255,255))

      # Placing buttons
      image_button = button.Button(x, y, image, 1)
      
      # Update item equipped stasis
      self.equipped = get_self("equipped", self.type, self.numb)               
      return image_button
   
   
 #
   def purchasing_item(self):
       purchase = Tk()
       purchase.geometry("400x150")
       purchase.minsize(400,150)
       purchase.maxsize(400,150)

       wallet = int(get_cash(cursor_stats, "cash", "stats", "id", 1))

       if int(self.price) > wallet:
          required_cash = int(self.price)-wallet
          urbroke = Label(purchase, text = "Not enough cash. \n You need {} more cash to purchase this item".format(required_cash))
          urbroke.pack()

          def close():
              purchase.destroy()

          closemenu = Button(purchase, text = "Close", command = close)
          closemenu.pack()
       
       else:
           remaining_cash = wallet - int(self.price)
           purchase_label = Label(purchase, text = "Would you like to buy this item for ${}?\n You would have ${} left over".format(self.price, remaining_cash))
           purchase_label.grid(row = 0, column = 0)
           button_grid = Frame()
           button_grid.grid(row = 1, column = 0)
    
           def buy(price, wallet):
             
             ### Replaces the "LOCKED" in "unlocked" into "UNLOCKED" ###
             cursor.execute("""UPDATE inventory_test
                           SET unlocked = 'UNLOCKED'
                           WHERE id = ?;""", (self.id,))

             ### Deduces cash and rewrite into "stats.txt" file for future use ###
             self.unlocked = "UNLOCKED"
             wallet -= price 
             cursor_stats.execute(f"""UPDATE stats
                           SET cash = '{wallet}'
                           WHERE id = 1;""")

             ### Removes the purchase window ###
             purchase.destroy()
         
           conform_button = Button(button_grid, text = "Buy", command= lambda: buy(int(self.price), wallet))
           conform_button.grid(row = 0, column = 1)

           def cancel():
                purchase.destroy()

           cancel_button = Button(button_grid, text = "Cancel", command = cancel)
           cancel_button.grid(row = 0, column  = 0)
       purchase.mainloop()




   def equipping(self):
      if self.equipped == "UNEQUIPPED":
         cursor.execute("""UPDATE inventory_test
                  SET equipped = 'UNEQUIPPED'
                  WHERE type = ?;""", (self.type,))
         connection.commit()
         cursor.execute("""UPDATE inventory_test
                  SET equipped = 'EQUIPPED'
                  WHERE id = ?;""", (self.id,))

      else:
         return
#-----------------------------------------------------------------------------------------#












##### CREATE SHOP ITEMS #######
# --------------------------- #
def create_item(type, num):
   item = Shopitem(type, num)
   return item

def item_button(type, numb, x, y):
   if Shopitem.pasting_image(create_item(type, numb), x, y).draw(win): 
      if create_item(type, numb).unlocked == "LOCKED":
         Shopitem.purchasing_item(create_item(type, numb))
      else:
         Shopitem.equipping(create_item(type, numb))

   #### CREATES AN PRICETAG #####
   if create_item(type, numb).unlocked == "LOCKED":
      get_price(type, numb, x, y)   

   else:
      check_equipped(type, numb, x, y)

# --------------------------- #


##### BUTTONS FOR SHOP ITEM ###### 
# --------------------------- # 


def darken_button(x, y, size, frame):
      image = pygame.image.load("Spritesheet_Buttons.png")
      image.fill((125,125,125), special_flags= pygame.BLEND_MIN)
      image = spritesheet.SpriteSheet(image)
      image = spritesheet.SpriteSheet.get_image(image, frame, 80, 55, (0,0,0))
      width = image.get_width()
      height = image.get_height()
      image = pygame.transform.scale(image, (int(width * size), int(height * size)))
      win.blit(image, (x, y))


def paste_item_buttons(x,y, size):
   global menu, slide
   ears_button = button.Button(x, y, spritesheet.SpriteSheet.get_image((spritesheet.SpriteSheet(pygame.image.load("Spritesheet_Buttons.png"))), 0, 80, 55, (0,0,0)), size)
   eyes_button = button.Button(x + 25 + (50*size), y, spritesheet.SpriteSheet.get_image((spritesheet.SpriteSheet(pygame.image.load("Spritesheet_Buttons.png"))), 1,80, 55, (0,0,0)), size)
   body_button = button.Button(x + 50 +(100*size), y, spritesheet.SpriteSheet.get_image((spritesheet.SpriteSheet(pygame.image.load("Spritesheet_Buttons.png"))), 2, 80, 55, (0,0,0)), size)
   legs_button = button.Button(x + 75 + (150*size), y, spritesheet.SpriteSheet.get_image((spritesheet.SpriteSheet(pygame.image.load("Spritesheet_Buttons.png"))), 3, 80, 55, (0,0,0)), size)
   
   if ears_button.draw(win):
      menu = "EARS"
      slide = 0
   if eyes_button.draw(win):
      menu = "EYES"
      slide = 0
   if body_button.draw(win):
      menu = "BODY"
      slide = 0
   if legs_button.draw(win):
      menu = "LEGS"
      slide = 0

   if menu == "EARS":
      darken_button(x,y, size, 0)
   if menu == "EYES":
      darken_button((x + 25 + (50*size)), y, size, 1)
   if menu == "BODY":
      darken_button((x + 50 + (100*size)), y, size, 2)
   if menu == "LEGS":
      darken_button((x + 75 + (150*size)), y, size, 3)
   
     

# --------------------------- #


def open_dress():
 global menu, slide, connection, cursor, connection_stats, cursor_stats
 
 ### Connection and cursor ###
 connection = sqlite3.connect("inventory_test.db")
 cursor = connection.cursor()

 connection_stats = sqlite3.connect("stats.db")
 cursor_stats = connection_stats.cursor()


 active = True
 menu = "EARS"
 slide = 0

 
 win = pygame.display.set_mode((330,240))
 while active == True:
   for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            active = False
   win.fill((255,255,255))

   paste_item_buttons(20, 100, 0.5)

   if menu == "EARS": 
    
    if slide == 0:
     item_button("EARS", 1, 0,0)
     item_button("EARS", 2, 50, 0)
     item_button("EARS", 3, 0, 50)
     item_button("EARS", 4, 50, 50)

    if slide == 1:
     pass
    

   if menu == "EYES": 
    item_button("EYES", 1, 0,0)
    item_button("EYES", 2, 50, 0)
    item_button("EYES", 3, 0, 50)
    item_button("EYES", 4, 50, 50)


   if menu == "BODY": 
    item_button("BODY", 1, 0,0)
    item_button("BODY", 2, 50, 0)
    item_button("BODY", 3, 0, 50)
    item_button("BODY", 4, 50, 50)


   if menu == "LEGS":
    item_button("LEGS", 1, 0,0)
    item_button("LEGS", 2, 50, 0)
    item_button("LEGS", 3, 0, 50)
    item_button("LEGS", 4, 50, 50)



   connection.commit()
   pygame.time.delay(5)
   pygame.display.update()
 win = pygame.display.set_mode((560, 775)) 
 connection.close()


