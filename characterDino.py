import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, group, image_path,
                 collision_sprites
                 ):
        super().__init__(group)

        self.image = pygame.image.load(image_path)
        # Both directions, so the sprite can turn while walking
        flipped = pygame.transform.flip(self.image, True, False)
        if image_path in FACES_LEFT:
            self.left_image, self.right_image = self.image, flipped
        else:
            self.left_image, self.right_image = flipped, self.image
        self.rect = self.image.get_rect(center = pos)
        self.hitbox = self.rect.copy().inflate((-40, -40))
        self.collision_sprites = collision_sprites

        #miovement atts
        self.direction = pygame.math.Vector2()
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = SPEED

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

    def collision(self, direction):
        # Checked one axis at a time so the player slides along walls
        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.hitbox):
                if direction == 'horizontal':
                    if self.direction.x > 0:
                        self.hitbox.right = sprite.rect.left
                    if self.direction.x < 0:
                        self.hitbox.left = sprite.rect.right
                    self.rect.centerx = self.hitbox.centerx
                    self.pos.x = self.hitbox.centerx
                if direction == 'vertical':
                    if self.direction.y > 0:
                        self.hitbox.bottom = sprite.rect.top
                    if self.direction.y < 0:
                        self.hitbox.top = sprite.rect.bottom
                    self.rect.centery = self.hitbox.centery
                    self.pos.y = self.hitbox.centery

    def face_direction(self):
        if self.direction.x > 0:
            self.image = self.right_image
        elif self.direction.x < 0:
            self.image = self.left_image

            
    def move(self,dt):

        if self.direction.magnitude() > 0:
            self.direction = self.direction.normalize()

        #horizontal movement
        self.pos.x += self.direction.x * self.speed * dt
        self.hitbox.centerx = round(self.pos.x)
        self.rect.centerx = self.hitbox.centerx
        self.collision('horizontal')
        
        #vertical movement
        self.pos.y += self.direction.y * self.speed * dt
        self.hitbox.centery = round(self.pos.y)
        self.rect.centery = self.hitbox.centery
        self.collision('vertical')
        
    def update(self, dt):
       self.input()
       self.face_direction()
       self.move(dt)