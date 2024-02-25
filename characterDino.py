import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, group, 
                 #obstacle_sprites
                 ):
        super().__init__(group)

        self.image = pygame.image.load('images/OldDinoFacingRight.png')
        self.rect = self.image.get_rect(center = pos)
        self.hitbox = self.rect.copy().inflate((-126, -70))

        #miovement atts
        self.direction = pygame.math.Vector2()
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = SPEED

        #self.obstacle_sprites = obstacle_sprites

    def input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.direction.y = -1
        elif keys[pygame.K_s]:
            self.direction.y = 1
        else:
            self.direction.y = 0

        if keys[pygame.K_d]:
            self.direction.x = 1
        elif keys[pygame.K_a]:
            self.direction.x = -1
        else:
            self.direction.x = 0

    def stop_movement(self):
        # Move the player back to the previous position before the collision
        self.rect.center = self.previous_position
        self.hitbox.center = self.rect.center
        self.pos = pygame.math.Vector2(self.rect.center)  # Update player position to match rect

            
    def move(self,dt):

        self.previous_position = self.rect.center

        if self.direction.magnitude() > 0:
            self.direction = self.direction.normalize()

        #horizontal movement
        self.pos.x += self.direction.x * self.speed * dt
        self.hitbox.centerx = round(self.pos.x)
        self.rect.centerx = self.hitbox.centerx
        #self.collision('horizontal')
        
        #vertical movement
        self.pos.y += self.direction.y * self.speed * dt
        self.hitbox.centery = round(self.pos.y)
        self.rect.centery = self.hitbox.centery
        #self.collision('vertical')

    

    # def collision(self,direction):
    #     if direction == 'horizontal':
    #         for sprite in self.obstacle_sprites:
    #             if sprite.rect.colliderect(self.rect):
    #                 if self.direction.x > 0: #moving right
    #                     self.rect.right = sprite.rect.left
    #                 if self.direction.x < 0:
    #                     self.rect.left = sprite.rect.right

    #     if direction == 'vertical':
    #         for sprite in self.obstacle_sprites:
    #             if sprite.rect.colliderect(self.rect):
    #                 if self.direction.y > 0: #moving down
    #                     self.rect.bottom = sprite.rect.top
    #                 if self.direction.y < 0:
    #                     self.rect.top = sprite.rect.bottom

    # def collision(self, direction):
    #     for sprite in self.collision_sprites.sprites():
    #         if hasattr(sprite, 'hitbox'):
    #             if sprite.hitbox.colliderect(self.hitbox):
    #                 if direction == 'horizontal': 
    #                     if self.direction.x > 0: #moving right
    #                         self.hitbox.right = sprite.hitbox.left 
    #                     if self.direction.x < 0: #moving left
    #                         self.hitbox.left = sprite.hitbox.right
    #                     self.rect.centerx = self.hitbox.centerx
    #                     self.pos.x = self.hitbox.centerx
                    
    #                 if direction == 'vertical': 
    #                     if self.direction.y > 0: #moving up
    #                         self.hitbox.bottom = sprite.hitbox.top 
    #                     if self.direction.y < 0: #moving left
    #                         self.hitbox.top = sprite.hitbox.bottom
    #                     self.rect.centerx = self.hitbox.centerx
    #                     self.pos.y = self.hitbox.centerx
                    
                    
        
    def update(self, dt):
       self.input()
       self.move(dt)



    
