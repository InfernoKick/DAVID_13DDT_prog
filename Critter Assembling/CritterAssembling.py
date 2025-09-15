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


window_width = 560
window_height = 775



win = pygame.display.set_mode((window_width, window_height)) 
pygame.display.set_caption("Critter Assembling") 
run = True

x = 100
y = int(round(window_height / 2, 0))



torso = pygame.image.load("TorsoIdle.png") 
legs = pygame.image.load("LegsIdle.png")
eyes = pygame.image.load("EyeIdle.png")
ears = pygame.image.load("Ears.png")

move = "right"
counter = 0
walk_count = 0
walk_frame = 0
wait = 0
waittime = 0
idle_random = 0

while run: 
    pygame.time.delay(15)
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            run = False
    
    
    
    if move != "":
        walk_count += 1
        if walk_count == 1 and walk_frame == 0:
            legs = pygame.image.load("Walk#1.png")
            eyes = pygame.image.load("EyeMove.png")
            torso = pygame.image.load("TorsoMove.png")
            ears = pygame.image.load("EarsMove.png")
            if move == "right":
                      legs = pygame.transform.flip(legs, TRUE, FALSE)
                      eyes = pygame.transform.flip(eyes, TRUE, FALSE)
                      torso = pygame.transform.flip(torso, TRUE, FALSE)
                      ears = pygame.transform.flip(ears, TRUE, FALSE)

        if walk_count == 25:
            walk_frame += 1
            choose_frame = walk_frame % 4
            if choose_frame == 0:
               legs = pygame.image.load("Walk#1.png")
               if move == "right":
                  legs = pygame.transform.flip(legs, TRUE, FALSE)
            if choose_frame == 1:
               legs = pygame.image.load("Walk#2.png")
               if move == "right":
                  legs = pygame.transform.flip(legs, TRUE, FALSE)
            if choose_frame == 2:
               legs = pygame.image.load("Walk#3.png")
               if move == "right":
                   legs = pygame.transform.flip(legs, TRUE, FALSE)
            if choose_frame == 3:  
               legs = pygame.image.load("Walk#4.png")
               if move == "right":
                   legs = pygame.transform.flip(legs, TRUE, FALSE)

            walk_count = 0
        
    



    if move == "":
        torso = pygame.image.load("TorsoIdle.png") 
        legs = pygame.image.load("LegsIdle.png")
        eyes = pygame.image.load("EyeIdle.png")
        ears = pygame.image.load("Ears.png")
        wait += 1
        if waittime == 0:
           waittime = random.randint(175, 250)
        
        idle_random +=1
        if idle_random == 1:
            blink_counter = random.randint(60,150)
        if idle_random >= blink_counter:
            eyes = pygame.image.load("EyeBlink.png")
        if idle_random > blink_counter + 2:
            eyes = pygame.image.load("EyeIdle.png")
            idle_random = 0


        if wait == waittime:
            if x<=300:
               move = "right"
               waittime = 0
            if x > 300:
                move = "left"
                waittime = 0


    if move == "right":
        x += 1
        counter = counter + 1
        if counter > 300:
            move = ""
            counter = 0 
            walk_count = 0
            walk_frame = 0
            wait = 0
   
    if move == "left":
        x -= 1
        counter = counter + 1
        if counter > 300:
            move = ""
            counter = 0
            walk_count = 0
            walk_frame = 0
            wait = 0
    

    
    win.fill("white")
    win.blit(torso, (x, y)) 
    win.blit(eyes, (x + 1, y))
    win.blit(ears, (x, y- 33))  
    win.blit(legs, (x-5, y+46))

    pygame.display.update() 

pygame.quit()
