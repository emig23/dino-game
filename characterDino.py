import pygame

class Dinosaur:
    def __init__(self, dino_game):
        self.screen = dino_game.screen
        self.screen_rect = dino_game.screen.get_rect()

        self.image = pygame.image.load('images/Testing Block.png')
        self.rect = self.image.get_rect()
        self.rect.center = self.screen_rect.center

    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def move_right(self):
        self.rect.x += 10

    def move_left(self):
        self.rect.x -= 10

    def move_down(self):
        self.rect.y += 10

    def move_up(self):
        self.rect.y -= 10
