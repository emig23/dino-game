import pygame

class Dinosaur:
    def __init__(self, dino_game):
        self.screen = dino_game.screen
        pygame.display 
        self.screen_rect = dino_game.screen.get_rect()

        self.image = pygame.image.load('images/Testing Block.png')
        self.rect = self.image.get_rect()

        self.rect.center = self.screen_rect.center

    def blitme(self):
        self.screen.blit(self.image, self.rect)