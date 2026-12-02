import pygame
from settings import *
from characterDino import Player
from sprites import Generic
from enemyDino import Enemy

class Level:
    def __init__(self, player_image):

        #get the display surface
        self.display_surfaces = pygame.display.get_surface()

        self.player_image = player_image

        #seperate groups
        self.all_sprites = CameraGroup()
        self.collision_sprites = pygame.sprite.Group()
        self.enemy_sprites = pygame.sprite.Group()

        self.setup()

    def setup(self):
        # collion tiles
        collision_data = [
            "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
            "x          xxxxxx    xxx           x                     x",
            "x         xx     xxxxxx             xx                   x",
            "x    xxxxx          xx                x                  x",
            "x   x              xxx                 xx                x",
            "x   x               xx                   x               x",
            "x   x               xx                   x               x",
            "x   x               xx                   x               x",
            "x    x              xx                   x               x",
            "x     xxx           xx                   x               x",
            "x        x         x  xxxxxxxx   xxxxxxxx                x",
            "x        x         xxxxxxxxxxx   xxxxxxxxxxxxxx          x",
            "x         x                                    x         x",
            "x        x                                     x         x",
            "x       xx                                    x          x",
            "x      x                                      xx         x",
            "x      x                                       xx        x",
            "x     x                                          x       x",
            "x     x                                           x      x",
            "x    x                                            x      x",
            "x   x                                             x      x",
            "x   x                                             x      x",
            "x  x                                              x      x",
            "x  x                                              x      x",
            "x  x                                              x      x",
            "x  x                                              x      x",
            "x  x                                              x      x",
            "x  x                                             x       x",
            "x  x                                             x       x",
            "x   x                                            x       x",
            "x   x                                           x        x",
            "x   x                                          xxxxx     x",
            "x   x                                        xxxx   x    x",
            "x    xx                                     x  x    x    x",
            "x      x                                   xxxx     x    x",
            "x       x                          xx   x xxxx      x    x",
            "x        xx                      xxxx   xxxx        x    x",
            "x          xx                   x xxx   xx          x    x",
            "x           x                  x x                  x    x",
            "x           x                  x x                   x   x",
            "x           x                 x x                    x   x",
            "x            x               x x                     x   x",
            "x             x           xxx x                      x   x",
            "x              x          x  x                      x    x",
            "x               xxxxxxxxxxx x                       x    x",
            "x                           x                       x    x",
            "x                           x                      x     x",
            "x                            xxxxx    xx           x     x",
            "x                                 xxxx  xxxxxxx   x      x",
            "x                                              xxx       x",
            "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
        ]

        for row_index, row in enumerate(collision_data):
            for col_index, col in enumerate(row):
                x = col_index * TILESIZE
                y = row_index * TILESIZE
                if col == 'x':
                    Generic((x, y), pygame.Surface((TILESIZE, TILESIZE)), self.collision_sprites)

        
        Generic(pos = (0,0),
                surf = pygame.image.load('images/map.png').convert_alpha(),
                groups = self.all_sprites)
        self.player = Player((1000, 1000), self.all_sprites, self.player_image, self.collision_sprites)
        
        enemy_positions = [(2000, 2000), (2700, 3000), (2000, 450), (2400, 3000), (1000, 2000), (2400, 1000), (500, 500)]  # Example enemy positions
        for pos in enemy_positions:
            enemy = Enemy(pos, self.enemy_sprites)
            self.all_sprites.add(enemy)

    def run(self, dt):
        self.display_surfaces.fill('paleturquoise')
        self.all_sprites.custom_draw(self.player)
        self.all_sprites.update(dt)
        self.check_collision()
        
    def check_collision(self):
        # Check collision between player and enemy sprites
        enemy_collisions = pygame.sprite.spritecollide(self.player, self.enemy_sprites, True)
        for enemy in enemy_collisions:
            enemy.disappear()  # Make the enemy disappear upon collision with the player


class CameraGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.display_surface = pygame.display.get_surface()
        self.offset = pygame.math.Vector2()

    def custom_draw(self, player):
        self.offset.x = player.rect.centerx - self.display_surface.get_width() / 2
        self.offset.y = player.rect.centery - self.display_surface.get_height() / 2

        for sprite in self.sprites():
            offset_rect = sprite.rect.copy()
            offset_rect.center -= self.offset
            self.display_surface.blit(sprite.image, offset_rect)