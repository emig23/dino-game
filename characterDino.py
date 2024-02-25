import pygame

# class Dinosaur:
#     def __init__(self, dino_game):
#         self.screen = dino_game.screen
#         self.screen_rect = dino_game.screen.get_rect()

#         self.image = pygame.image.load('images/OldDinoFacingRight.png')
#         self.rect = self.image.get_rect()
#         self.rect.center = self.screen_rect.center

#         self.moving_right = False
#         self.moving_left = False
#         self.moving_up = False
#         self.moving_down = False

#     def blitme(self):
#         self.screen.blit(self.image, self.rect)

#     def movement(self):
#         if self.moving_right:
#             self.rect.x += 10
#         if self.moving_left:
#             self.rect.x -= 10
#         if self.moving_up:
#             self.rect.y += 10
#         if self.moving_down:
#             self.rect.y -= 10

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, group):
        super().__init__(group)

        #self.image = pygame.Surface((32, 64))
        #self.image.fill('green')
        self.image = pygame.image.load('images/OldDinoFacingRight.png')
        self.rect = self.image.get_rect(center = pos)

        #miovement atts
        self.direction = pygame.math.Vector2()
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = 500

    #def impot_assets():
    #    self.animations = 

    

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
            print('right')
            self.direction.x = 1
        elif keys[pygame.K_a]:
            print('left')
            self.direction.x = -1
        else:
            self.direction.x = 0
        #print(self.direction)
            
    def move(self,dt):

        if self.direction.magnitude() > 0:
            self.direction = self.direction.normalize()

        #hor movement
        self.pos.x += self.direction.x * self.speed * dt
        self.rect.centerx = self.pos.x
        
            
        #vert movement
        self.pos.y += self.direction.y * self.speed * dt
        self.rect.centery = self.pos.y
        

    def update(self, dt):
       self.input()
       self.move(dt)



    
