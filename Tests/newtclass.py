import pygame
win = pygame.display.set_mode() 

class Newts():
   def __init__(self, ears, torso, eyes, legs):
     self.ears = ears
     self.torso = torso
     self.eyes = eyes
     self.legs = legs



   def place(self, x, y):
    win.blit(self.ears, (x, y - 33))  
    win.blit(self.torso, (x, y)) 
    win.blit(self.eyes, (x + 1, y))
    win.blit(self.legs, (x-5, y+46)) 
      