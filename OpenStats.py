import sqlite3
import pygame

 
pygame.init()




def create_text():
    pass

def openstats():
    connection = sqlite3.connect("stats.db")
    cursor = connection.cursor()
    win = pygame.display.set_mode((330,240))
    active = True
    while active == True:
     for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            active = False

        connection.commit()
        pygame.time.delay(5)
        pygame.display.update()
    connection.close()
