import pygame
from random import choice  # Import the choice function to select a random image
from settings import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, group):
        super().__init__(group)


        self.images = [
            pygame.image.load('images/ladybugEnemy.png'),
            pygame.image.load('images/trikeEnemy.png'),
            pygame.image.load('images/lizardEnemy.png'),
        ]
        #self.image = pygame.image.load('images/pixil-frame-0_7.png')  # Load enemy image
        #self.image = choice(self.images)
        self.image = pygame.transform.scale(choice(self.images), (200, 200))
        self.rect = self.image.get_rect(center=pos)

    def update(self, dt):
        # You can add any specific behavior for the enemy here, such as animation, movement, etc.
        pass

    def disappear(self):
        self.kill()  # Remove the enemy from the sprite group when it collides with the player
