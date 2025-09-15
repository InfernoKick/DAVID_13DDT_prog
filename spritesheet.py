import pygame

class SpriteSheet():
    def __init__(self, image):
        self.sheet = image

    def get_image(self, frame, width, height, colour, flip = "left"):
        image = pygame.Surface((width, height), pygame.SRCALPHA).convert_alpha()
        image.blit(self.sheet, (0, 0), ((frame * width), 0, width, height))
        if flip == "right":
            image = pygame.transform.flip(image, True, False)
        if colour != "None":
          image.set_colorkey(colour)
        return image
	