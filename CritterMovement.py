
import linecache
import time
import random
import pygame
import spritesheet
import sqlite3
import button

pygame.init()
clock = pygame.time.Clock()
white = (255,255,255)
win = pygame.display.set_mode((560, 775)) 
pastal_blue = (215,228,255)


hitbox_image = pygame.image.load("Img_hitbox.png").convert_alpha()
hitbox_image.fill((125,125,125), special_flags= pygame.BLEND_MIN)




def activate_images():
 global legs_sprite, eyes_sprite, torso_sprite, ears_sprite, white
 
 connect_inventory = sqlite3.connect("inventory_test.db")
 cursor_inv = connect_inventory.cursor()

 def get_image(type):
    cursor_inv.execute("SELECT filename FROM inventory_test WHERE equipped = 'EQUIPPED' AND type = ?", (type,))
    values = (str(cursor_inv.fetchall()).strip("'()[],)"))
    return values

 ears_sprite = spritesheet.SpriteSheet(pygame.image.load(get_image("EARS")).convert_alpha())
 eyes_sprite = spritesheet.SpriteSheet(pygame.image.load(get_image("EYES")).convert_alpha())
 torso_sprite = spritesheet.SpriteSheet(pygame.image.load(get_image("BODY")).convert_alpha())
 legs_sprite = spritesheet.SpriteSheet(pygame.image.load(get_image("LEGS")).convert_alpha())

 connect_inventory.close()
 

def movement_setup(x_length, y_length): # Sets up variables for critter movement so that the code doesn't break
  global x, y, x_back, y_back, move, walk_count, walk_frame, wait, waittime, idle_random, run, moving, ACTION, NUM_ALLOWED
  x = x_length / 2
  y = y_length / 2

  x_back = x
  y_back = y

  move = ""                                                # The direction my critter is moving
  walk_count = 0                                           # The amount of frames while the critter is moving
  walk_frame = 0                                           # The current walk frame the critter is on
  wait = 0                                                 # The amount of frames the program is idle
  waittime = 0                                             # A random amount of frames until
  idle_random = 0 
  run = True
  moving = False
  ACTION = ""
  NUM_ALLOWED = False


def new_location():
    global vel_x, vel_y, dis, new_x, new_y, dis_amount, move, moving, x, y
    NUM_ALLOWED = False
    # Prevents the critter from moving less than 30 feet... 
    while NUM_ALLOWED == False:
        new_x = random.randint(40, 500)
        new_y = random.randint(320, 670)

        dis_x = new_x - x
        dis_y = new_y - y

        e_x = dis_x
        e_y = dis_y

        if dis_x < 0:
            e_x = dis_x * -1

        if dis_y < 0:
            e_y = dis_y * -1
        
        if e_x > 50 and e_y > 50:
            NUM_ALLOWED = True

    
    dis = max(e_x, e_y)

    # Amount of pixels the critter is moving per frame
    vel = 1 

    # Critter moves more horizontally...
    if dis == e_x:
       # Sets up walk per frame on the X axis
       vel_x = vel
       # Walking left...
       if new_x < x:
           vel_x = vel_x * -1
       
       # Sets up walk per frame on Y axis
       vel_y = (e_y / e_x) * vel
       # Walking upwards...
       if new_y < y:
           vel_y = vel_y * -1
    
    # Critter moves more vertically...
    if dis == e_y:
       # Sets up walk per frame on Y axis
       vel_y = vel
       # Walking upwards...
       if new_y < y:
           vel_y = vel_y * -1
       # Sets up walk per frame on the X axis
       vel_x= (e_x / e_y) * vel
       # Walking left...
       if new_x < x:
           vel_x = vel_x * -1

    # The amount of walking frames required for the critter to reach it's destination
    dis = dis/vel

    # A frame tracker to count the amount of frames while the critter is moving
    dis_amount = 0

    # Determine if the critter is moving left or right
    if x > new_x:
        move = "left"
    if x < new_x:
        move = "right"
    
    # Sets Moving to True...
    moving = True


def walk():
    global moving, wait, waittime, idle_random, blink_counter,x_back, y_back, x, y, walk_count, walk_frame, choose_frame, dis_amount, dis, move, legs, eyes, torso, ears, old_cursor_location_x, old_cursor_location_y

    ### Gathers image ###
    activate_images()
    
    ### Code for dragging critter ###
    hitbox = button.Button(x-20, y - 40, hitbox_image, 1.1)
    if hitbox.draw(win):

        ### Get the cursor location to drag critter ###
        cursor_location = str(pygame.mouse.get_pos())
        cursor_location.strip('()[]\n""')
        cursor_location = cursor_location.split()
        
        cursor_location_x = int(str(cursor_location[0]).strip("),()"))
        cursor_location_y = int(str(cursor_location[1]).strip("),()"))

        movement_x = cursor_location_x - old_cursor_location_x
        movement_y = cursor_location_y - old_cursor_location_y

        if old_cursor_location_y != 0 and old_cursor_location_y != 0:
           if (x_back+movement_x) > 50 and (x_back+movement_x) < 510:
              x_back += movement_x
           y_back += movement_y
           print(f"{x_back},{y_back}")

        old_cursor_location_x = cursor_location_x
        old_cursor_location_y = cursor_location_y

        moving = False
        wait = 0
        waittime = 0


    else:
      old_cursor_location_x = 0
      old_cursor_location_y = 0
      # While the critter is walking...
      if moving == True:
        
        # Moving the location of the critter...
        x_back += vel_x
        y_back += vel_y
        
        # Setting up walking animation...
        walk_count += 1
        if walk_count == 1 and walk_frame == 0:
            legs = spritesheet.SpriteSheet.get_image(legs_sprite, 1, 100, 100, pastal_blue, move)
            eyes = spritesheet.SpriteSheet.get_image(eyes_sprite, 1, 100, 100, pastal_blue, move)
            torso = spritesheet.SpriteSheet.get_image(torso_sprite, 1, 100, 100, pastal_blue, move)
            ears = spritesheet.SpriteSheet.get_image(ears_sprite, 1, 100, 100, pastal_blue, move)

        # Code For Walking Animation...
        if walk_count == 35:
            walk_frame += 1
            choose_frame = walk_frame % 4
            legs = spritesheet.SpriteSheet.get_image(legs_sprite,(choose_frame+1), 100, 100, pastal_blue, move)
            walk_count = 0
        
        dis_amount += 1

        # When the critter has reached it's destination...
        if dis_amount >= dis:
           
            # Just to make sure that the critter has reach it's destination           
            x = new_x
            y = new_y
            x_back = x
            y_back = y

            # Resets walking variables
            move = "" 
            walk_count = 0
            walk_frame = 0
            wait = 0
            moving = False

    # If the Critter is Idle...
      if moving == False:
        ears = spritesheet.SpriteSheet.get_image(ears_sprite, 0, 100, 100, pastal_blue)
        torso = spritesheet.SpriteSheet.get_image(torso_sprite, 0, 100, 100, pastal_blue)
        legs = spritesheet.SpriteSheet.get_image(legs_sprite, 0, 100, 100, pastal_blue)
        eyes = spritesheet.SpriteSheet.get_image(eyes_sprite, 0, 100, 100, pastal_blue)
        
        wait += 1

        # Selects an random amount of frames for the critter to stay idle...
        if waittime == 0:
           waittime = random.randint(300, 500)
        
        # Program for blinking...
        idle_random += 1
        if idle_random == 1:
            blink_counter = random.randint(200,300)
        if idle_random >= blink_counter:
            eyes = spritesheet.SpriteSheet.get_image(eyes_sprite, 2, 100, 100, pastal_blue)
        if idle_random > blink_counter + 2:
            eyes = spritesheet.SpriteSheet.get_image(eyes_sprite, 0, 100, 100, pastal_blue)
            idle_random = 0

        # After being idle for a set amount of minutes...
        if wait == waittime:
           idle_random = 0
           new_location()
           print("{},{}".format(new_x,new_y))
        
        
        
    # Rounds Co-Ordinates for Smoother Travels...
    x = int(round(x_back, 0))
    y = int(round(y_back, 0))

    # Construct Critter...
    win.blit(torso, (x-50, y)) 
    win.blit(legs, (x-50, y+52))
    win.blit(ears, (x-50, y-69))  
    win.blit(eyes, (x-50, y))
    

def pickedup(x, y):
    pass

#run = True

#movement_setup(560, 775)
#new_location()
#while run: 
  #  win.fill("white")

   # for event in pygame.event.get(): 
     #   if event.type == pygame.QUIT: 
       #     run = False
  
   # walk()
    #pygame.display.update()
   # clock.tick(50)
#pygame.quit()