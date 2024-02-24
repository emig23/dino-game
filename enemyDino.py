import pygame

class Dinosaur:
    def __init__(self, dino_game):
        self.screen = dino_game.screen
        self.screen_rect = dino_game.screen.get_rect()

        self.image = pygame.image.load('images/Dinosaur.jpg')
        self.rect = self.image.get_rect()

        self.rect.center = self.screen_rect.center
        
class attackMoves:
    pass
        
class characterDino:
    def __init__(self):
        self.health = 100
    def changeHealth(self, amount):
        self.health += amount
    def getHealth(self):
        return self.health
    
    
def attackDino():
    dino = characterDino()
    dino.changeHealth(-10)
    
        