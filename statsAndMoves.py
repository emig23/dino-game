import pygame
import mechanics

class menuOptions:
    def __init__(self):
        self.attack = 1
        self.item = 2
    
    def getOption(self, option):
        if option == 1:
            return self.attack
        elif option == 2:
            return self.item


class attackMoves:
    def __init__(self):
        self.tackle = -10
        self.bite = -20
        self.bitchSlap = -300
        self.trample = -25
        
    def getattack(self, attack):
        if attack == 1:
            return self.tackle
        elif attack == 2:
            return self.bite
        elif attack == 3:
            return self.bitchSlap
        elif attack == 4:
            return self.trample
        
class characterDino:
    def __init__(self):
        self.health = 100
    def changeHealth(self, amount):
        self.health += amount
    def getHealth(self):
        return self.health
    
    
def attackDino():
    character = characterDino()
    character.changeHealth(-10)