import pygame
from startingMenu import *

class attackMoves:
    def __init__(self):
        self.tackle = -10
        self.bite = -20
        self.backHand = -300
        self.trample = -25
        
    def getattack(self, attack):
        if attack == 1:
            return self.tackle
        elif attack == 2:
            return self.bite
        elif attack == 3:
            return self.backHand
        elif attack == 4:
            return self.trample
        
class DinoHealth:
    def __init__(self):
        self.health = 100
    def changeHealth(self, amount):
        self.health += amount
    def getHealth(self):
        return self.health
    
    
def attackDino():
    character = DinoHealth()
    character.changeHealth(-10)

