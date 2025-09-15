from tkinter import *
from tkinter import *
from tkinter import ttk
import linecache
import time
root = Tk()
import random
import pygame

gamer = Tk()
pygame.init()


win = pygame.display.set_mode((560, 775)) 
pygame.display.set_caption("Look at this devious looking critter O_O") 


x = 200 # Location of the square on the X axis
y = 500 # Location of the square on the Y axis

vel = 1 # The distance the square moves per frame
run = True
random.seed(10)
img_newts = pygame.image.load("Newts Placeholder.png")
new_y = 0
new_x = 0

def new_location():
    global gradient, gline


    gline = ""
    gradient = 0

    dis_line = FALSE
    while dis_line == FALSE:
       new_x = random.randint(40, 500)
       new_y = random.randint(320, 670)
   
       print(str(new_x) + ", " + str(new_y))

       dis_x = new_x - x
       dis_y = new_y - y
   
       if dis_x > -50 and dis_x < 50:
            dis_line = FALSE
   
       if dis_y > -50 and dis_y < 50:
            dis_line = FALSE
        
       else: 
            dis_line = TRUE

    if dis_x < 0:
             equation_x = dis_x * -1
    else: 
             equation_x = dis_x
 
    if dis_y < 0:
             equation_y = dis_y * -1
    else: 
             equation_y = dis_y

    if equation_x > equation_y:
             gradient = dis_y / dis_x
             gline = "X"
             
    if equation_y > equation_x:
             gradient = dis_x / dis_y
             gline = "Y"
   
    print(dis_x)
    print(dis_y)
    print(gline)
             
new_location()


while run: 
    
    
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            run = False
	 
     
    
    if x != new_x and y != new_y:
        if gline == "X":
             # Moving by Y axis
             if y == new_y:
                  pass
             if new_y > y:
                  y = int(round(y+gradient, 0))
             if new_y < y:
                  y = int(round(y-gradient, 0))
            
        
             
             # Moving by X axis

             if x > new_x:
                 x = x-vel
             if x < new_x:
                 x = x + vel
             
             
        if gline == "Y":
             
             # Moving by X axis
             if new_x > x:
                  x = int(round(x + gradient, 0))
             if new_x < x:
                  x = int(round(x - gradient, 0))
             else: 
                  pass
     
             # Moving by Y axis
             if y > new_y:
                 y = y - vel
             if y < new_y:
                 y = y + vel
             else: 
                  pass
         


    
    win.fill("white")
    win.blit(img_newts, (x, y)) 
    print("{}, {}".format(x, y))
    pygame.display.update() 
    pygame.time.delay(500) 
pygame.quit()