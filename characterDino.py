import pygame

class Dinosaur:
    def __init__(self, dino_game):
        self.screen = dino_game.screen
        self.screen_rect = dino_game.screen.get_rect()

        self.image = pygame.image.load('images/OldDinoFacingRight.png')
        self.rect = self.image.get_rect()
        self.rect.center = self.screen_rect.center

        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def movement(self):
        if self.moving_right:
            self.rect.x += 10
        if self.moving_left:
            self.rect.x -= 10
        if self.moving_up:
            self.rect.y += 10
        if self.moving_down:
            self.rect.y -= 10




    
