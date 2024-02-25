import pygame
from settings import *
from characterDino import Player
from sprites import Generic

class Level:
    def __init__(self):

        #get the display surface
        self.display_surfaces = pygame.display.get_surface()

        #seperate groups
        self.all_sprites = CameraGroup()

        self.setup()

    def setup(self):
        Generic(pos = (0,0),
                surf = pygame.image.load('images/map.png').convert_alpha(),
                groups = self.all_sprites)
        self.player = Player((640, 360), self.all_sprites)

    def run(self, dt):
        self.display_surfaces.fill('black')
        self.all_sprites.custom_draw(self.player)
        self.all_sprites.update(dt)

class CameraGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.display_surface = pygame.display.get_surface()
        self.offset = pygame.math.Vector2()

    def custom_draw(self, player):
        self.offset.x = player.rect.centerx - WIDTH / 2
        self.offset.y = player.rect.centery - HEIGHT / 2

        for sprite in self.sprites():
            offset_rect = sprite.rect.copy()
            offset_rect.center -= self.offset
            self.display_surface.blit(sprite.image, offset_rect)

