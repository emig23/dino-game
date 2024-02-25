import pygame
from settings import *
from characterDino import Player
from sprites import Generic
from enemyDino import Enemy
#from pytmx.util_pygame import load_pygame

class Level:
    def __init__(self):

        #get the display surface
        self.display_surfaces = pygame.display.get_surface()

        #self.visible_sprites = pygame.sprite.Group()
        #self.obstacle_sprites = pygame.sprite.Group()

        #seperate groups
        self.all_sprites = CameraGroup()
        self.collision_sprites = pygame.sprite.Group()
        self.enemy_sprites = pygame.sprite.Group()

        #self.create_map()
        self.setup()

    # def create_map(self):
    #     tmx_data = load_pygame('data/map.tmx')

    #     for row_index,row in enumerate(WORLD_MAP):
    #         for col_index, col in enumerate(row):
    #             x = col_index * TILESIZE
    #             y = row_index * TILESIZE
    #             if col == 'x':
    #                 Tile((x,y), [self.visible_sprites,self.obstacle_sprites])
    #             if col == 'p':
    #                 self.player = Player((x,y),[self.visible_sprites],self.obstacle_sprites)

    def setup(self):
        #tmx_data = load_pygame('data/map.tmx')

        # collion tiles
        # for x, y, surf in tmx_data.get_layer_by_name('Collision').tiles():
        #     Generic((x * TILE_SIZE, y * TILE_SIZE), pygame.Surface((TILE_SIZE, TILE_SIZE)), self.collision_sprites)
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
                else:
                    # Non-collision tiles
                    Generic((x, y), pygame.Surface((TILESIZE, TILESIZE)), self.all_sprites)

        
        Generic(pos = (0,0),
                surf = pygame.image.load('images/map.png').convert_alpha(),
                groups = self.all_sprites)
        self.player = Player((1000, 1000), self.all_sprites, 'images/BigBird.png')
        
        enemy_positions = [(2000, 2000), (3000, 3000), (1000, 1000), (3000, 3000), (2000, 2000), (4000, 1000)]  # Example enemy positions
        for pos in enemy_positions:
            enemy = Enemy(pos, self.enemy_sprites)
            self.all_sprites.add(enemy)

        self.player = Player((1000, 1000), self.all_sprites, 'images/BigBird.png')

    def run(self, dt):
        self.display_surfaces.fill('black')
        self.all_sprites.custom_draw(self.player)
        self.all_sprites.update(dt)
        self.check_collision()
       #self.visible_sprites.draw(self.visible_sprites)
        
    def check_collision(self):
        # Check collision between player and collision sprites
        collisions = pygame.sprite.spritecollide(self.player, self.collision_sprites, False)
        for collision in collisions:
            # Example: Stop player movement if colliding with a solid object
            self.player.stop_movement()

        # Check collision between player and enemy sprites
        enemy_collisions = pygame.sprite.spritecollide(self.player, self.enemy_sprites, True)
        for enemy in enemy_collisions:
            enemy.disappear()  # Make the enemy disappear upon collision with the player
            #self.enemy_sprites.remove(enemy)


class CameraGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.display_surface = pygame.display.get_surface()
        self.offset = pygame.math.Vector2()

    def custom_draw(self, player):
        self.offset.x = player.rect.centerx - WIDTH / 1.5
        self.offset.y = player.rect.centery - HEIGHT / 1.5

        for sprite in self.sprites():
            offset_rect = sprite.rect.copy()
            offset_rect.center -= self.offset
            self.display_surface.blit(sprite.image, offset_rect)

