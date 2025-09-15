
class Person:
  def __init__(self, ears, torso, eyes, legs):
    self.ears = ears
    self.torso = torso
    self.eyes = eyes
    self.legs = legs

  def earsplustorso(self):
    equation = self.ears + self.torso
    print(equation)
  
  def earsplustorsotimeselse(self, times):
    equation = (int(self.ears) + int(self.torso))*times
    print(equation)

basic_ears = ["1", "2", "3"]
basic_torso = ["1", "2", "3"]
basic_eyes = ["1", "2", "3"]
basic_legs = ["1", "2", "3"]


man = Person(basic_ears[1], basic_torso[0], basic_eyes[2], basic_legs[2])
print(man.torso)

Person.earsplustorso(man)

Person.earsplustorsotimeselse(man, 8)

man.torso = 4
print (man.torso)








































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
   

























