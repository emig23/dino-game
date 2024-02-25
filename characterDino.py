import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, group):
        super().__init__(group)

        self.image = pygame.image.load('images/OldDinoFacingRight.png')
        self.rect = self.image.get_rect(center = pos)

        #miovement atts
        self.direction = pygame.math.Vector2()
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = SPEED

    def input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            #print('up')
            self.direction.y = -1
        elif keys[pygame.K_s]:
            #print('down')
            self.direction.y = 1
        else:
            self.direction.y = 0

        if keys[pygame.K_d]:
            self.direction.x = 1
        elif keys[pygame.K_a]:
            self.direction.x = -1
        else:
            self.direction.x = 0
        #print(self.direction)
            
    def move(self,dt):

        if self.direction.magnitude() > 0:
            self.direction = self.direction.normalize()

        #horizontal movement
        self.pos.x += self.direction.x * self.speed * dt
        self.rect.centerx = self.pos.x
        
        #vertical movement
        self.pos.y += self.direction.y * self.speed * dt
        self.rect.centery = self.pos.y
        
    def update(self, dt):
       self.input()
       self.move(dt)



    
