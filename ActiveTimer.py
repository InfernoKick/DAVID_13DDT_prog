import pygame
import Congrtulations
import button
import sqlite3

connection = sqlite3.connect("timestorage.db")
cursor = connection.cursor()

win_width = 560
win_length = 775
win = pygame.display.set_mode((win_width, win_length)) 
pygame.init()

mode = str("Study")
total_seconds = 0 
time_remaining = 0
black = (0,0,0)
white = (255,255,255)
over = False

def get_values(select):
  cursor.execute(f"SELECT {select} FROM timestorage")
  values = int((str(cursor.fetchall()).strip("'()[],)")))
  return values


def get_variables():
    global study_period_seconds, break_period_seconds, study_amount, total_seconds, time_remaining, mode, over, till50
    study_period_seconds = get_values("study_period")
    break_period_seconds = get_values("break_period")
    study_amount = get_values("study_amount")
    
    till50 = 0
    total_seconds = 0
    time_remaining = 0
    mode = "Study"
    over = True
   

def remaining_time(remaining_time):
   seconds = int(remaining_time % 60) #Current amount of seconds in the break
   minutes = int(remaining_time / 60) % 60 #Current amount of minutes in the break
   hours = int(remaining_time / 3600) #Current amount of hours in the break
   
   if hours < 10:
      hours_output = str("0{}".format(hours)) 
   else:
      hours_output = str(hours)
                    
   if minutes < 10:
      minutes_output = str("0{}".format(minutes)) 
   else: 
      minutes_output = str(minutes)

   if seconds < 10:
      seconds_output = str("0{}".format(seconds)) 
   else:
      seconds_output = str(seconds)

   remaining_time_string= ("    {} \n[{}:{}:{}]".format(mode,hours_output,minutes_output,seconds_output))
   return remaining_time_string


def text(text_colour, back_colour):
    font = pygame.font.Font('TVRUHH_SMOL.ttf', 32)
    text = font.render(remaining_time(time_remaining), True, text_colour, back_colour)
    textRect = text.get_rect()
    textRect.center = (win_width // 2, win_length // 2)
    if mode != "Inactive":
       win.blit(text, textRect)


def secondpassed():
    global study_amount, time_remaining, mode, over
    print(remaining_time(time_remaining))
    if time_remaining == 0:
              over = True
              if mode == "Study":
                mode = "Break"
                print("Break Time!")
                study_amount -= 1
                return

              if mode == "Break":
                mode = "Study"
                print("Study Over!")
                return
              
def everysecond():
  global study_period_seconds, break_period_seconds, study_amount, total_seconds, time_remaining, over, mode, till50
  if time_remaining <= 0 and over == True:
      
      if mode == "Study":
          time_remaining = study_period_seconds 

      if mode == "Break":
          time_remaining = break_period_seconds 

      over = False
    
  till50 += 1
  if till50 == 50:
      secondpassed()
      time_remaining -= 1
      if mode == "Study" and time_remaining >= 0:
          total_seconds += 1
      till50 = 0
      print(time_remaining)

      

       

def active_timer():
  global mode, total_seconds, time_remaining, over, till50, study_amount, total_seconds 

  cancel = pygame.image.load("Img_cancel_button.png")
  if mode != "Inactive":
      cancel_button = button.Button(200, 600, cancel, 0.5)
  else: 
      cancel_button = button.Button(1000, 1000, cancel, 0.5)
 

  if study_amount > 0:
   everysecond()

 
  if cancel_button.draw(win):
        time_remaining = 0
        study_amount = 0
      
          
  if study_amount == 0 and mode != "Inactive":
      pygame.display.update() 
      Congrtulations.congrats(total_seconds)
      mode = "Inactive"
      return(False)

  text(black, white)






      