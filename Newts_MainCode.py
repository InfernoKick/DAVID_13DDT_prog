# IMPORTS - UNIMPORTANT
import time
import pygame
import button
import TimerSetup
import ActiveTimer
import CritterMovement
import DressWindow
import CreateTable
import OpenStats
import sqlite3


connection = sqlite3.connect("timestorage.db")
cursor = connection.cursor()

connection_stats = sqlite3.connect("stats.db")
cursor_stats = connection.cursor()

cursor_stats.execute("DROP TABLE IF EXISTS stats")
cursor_stats.execute(""" 
               CREATE TABLE IF NOT EXISTS stats(
               id INTEGER PRIMARY KEY,
               cash INTEGER,
               study_streak INTEGER,
               time_spend_studying INTEGER,
               time_spend_break INTEGER,
               successful_studies INTEGER,
               items_owned INTEGER);""")

cursor_stats.execute("INSERT INTO stats(cash, study_streak, time_spend_studying, time_spend_break, successful_studies, items_owned) VALUES(?,?,?,?,?,?)", (200,0,0,0,0,0))


# Mandatory Pygame stuff - UNIMPORTANT
pygame.init()
win_width = 560
win_length = 775
win = pygame.display.set_mode((win_width, win_length)) 
pygame.display.set_caption("Newts") 
run = True
clock = pygame.time.Clock()
font = pygame.font.SysFont('Child Hood.otf',35)

text = font.render('quit' , True , "black")
bottombar = pygame.image.load("Img_BottomBar.png").convert_alpha()
background = pygame.image.load("Img_background.png")



def get_values(cursor, select, tablename, column, equals):
  cursor.execute(f"SELECT {select} FROM {tablename} WHERE {column} = ?", (equals,))
  values = (str(cursor.fetchall()).strip("'()[],)"))
  return values



### TASKBAR BUTTONS ###
# -------------------------------------------------------#
start = pygame.image.load("Img_start.png").convert_alpha()
dress = pygame.image.load("Img_Dress.png").convert_alpha()
stats = pygame.image.load("Img_Stats.png").convert_alpha()
hitbox_image = pygame.image.load("Img_hitbox.png").convert_alpha()



def currency_box(x,y):
    font = pygame.font.Font('Child Hood.otf',35)
    wallet = get_values(cursor_stats, "cash", "stats", "id", 1)
    text = font.render(("$" + str(wallet)), True, (255, 152, 91))
    moneyframe = pygame.image.load("Img_MoneyFrame.png")
    win.blit(moneyframe, (x-14,y))
    win.blit(text, (x, y))

active = False
done = False

CritterMovement.movement_setup(win_width, win_width)
CreateTable.create_table()

while run:  
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            run = False




    win.blit(background, (0,0))

    ### CURRENCY TAG ###
    currency_box(win_width - 80, 25)


    win.blit(bottombar, (0, 585))

    if active != True:
      start_button = button.Button(200, 721, start, 0.8)
      dress_button = button.Button(25, 721, dress, 0.8)
      stats_button = button.Button(375, 721, stats, 0.8)

      if start_button.draw(win):
         if not active:
             cursor.execute("DROP TABLE IF EXISTS timestorage")
             cursor.execute(""" 
               CREATE TABLE IF NOT EXISTS timestorage(
               id INTEGER PRIMARY KEY,
               mode TEXT NOT NULL,
               study_period INTEGER,
               break_period INTEGER,
               study_amount INTEGER,
               total_minutes INTEGER);""")
             cursor.execute("INSERT INTO timestorage (mode, study_period, break_period, study_amount, total_minutes) VALUES(?,?,?,?,?)", ("OFF", 0, 0, 0, 0,))
             connection.commit()
             TimerSetup.timer()
             cursor.execute("SELECT mode FROM timestorage")
             if (str(cursor.fetchall()).strip("'()[],)")) == "ON":
                    active = True
                    ActiveTimer.get_variables()


      if dress_button.draw(win):
           DressWindow.open_dress()
    

      if stats_button.draw(win):
          pass



    
    

   


    



    CritterMovement.walk()
    if active == True:
        if ActiveTimer.active_timer() == False:     # Activates the timer
            active = False     # Stops the timer code once finished


       
    

   

    pygame.display.update() 
    clock.tick(50)  #50 x 20ms = 1 second
pygame.quit()
