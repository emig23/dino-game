import pygame
from random import choice  # Import the choice function to select a random image

class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, group):
        super().__init__(group)


        self.images = [
            'images/ladybugEnemy.png',
            'images/trikeEnemy.png',
            'images/lizardEnemy.png',
        ]
        # Kept so the battle knows which enemy this is
        self.image_path = choice(self.images)
        self.image = pygame.transform.scale(pygame.image.load(self.image_path), (200, 200))
        self.rect = self.image.get_rect(center=pos)

    def update(self, dt):
        # You can add any specific behavior for the enemy here, such as animation, movement, etc.
        pass

    def disappear(self):
        self.kill()  # Remove the enemy from the sprite group when the player beats it