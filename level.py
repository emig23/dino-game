import pygame
from settings import *
from characterDino import Player
from sprites import Generic
from enemyDino import Enemy
from statsAndMoves import Battle, DinoHealth, DINO_STATS
from battle import BattleScreen
from startingMenu import Button
import music

class Level:
    def __init__(self, player_image):

        #get the display surface
        self.display_surfaces = pygame.display.get_surface()

        self.player_image = player_image
        # One health for the whole run, so damage carries over between fights
        self.player_health = DinoHealth(DINO_STATS[player_image]['health'])
        self.battle_screen = None
        self.battle_enemy = None

        self.font = pygame.font.Font(None, 36)
        self.message_font = pygame.font.Font(None, 40)
        self.title_font = pygame.font.Font(None, 100)
        width, height = self.display_surfaces.get_size()
        self.win_button = Button('Back to Menu', 300, 50, 'brown', (200, 200, 200), 'menu')
        self.win_button.rect = pygame.Rect(width // 2 - 150, height - 60, 300, 50)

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

        
        self.map_image = pygame.image.load('images/map.png').convert_alpha()
        Generic(pos = (0,0),
                surf = self.map_image,
                groups = self.all_sprites)
        self.player = Player((1000, 1000), self.all_sprites, self.player_image, self.collision_sprites)
        
        enemy_positions = [(2000, 2000), (2700, 3000), (2000, 450), (2400, 3000), (1000, 2000), (2400, 1000), (500, 500)]  # Example enemy positions
        for pos in enemy_positions:
            enemy = Enemy(pos, self.enemy_sprites)
            self.all_sprites.add(enemy)
        self.total_enemies = len(enemy_positions)

    def run(self, dt):
        if self.battle_screen:
            self.battle_screen.update()
            self.battle_screen.draw()
            self.draw_enemy_counter()
            return

        self.display_surfaces.fill('paleturquoise')
        self.all_sprites.custom_draw(self.player)
        if self.is_finished():
            self.draw_win_screen()
            return

        self.all_sprites.update(dt)
        self.check_collision()
        self.draw_enemy_counter()

    def is_finished(self):
        return len(self.enemy_sprites) == 0 and self.battle_screen is None

    def draw_button(self, rect, text, hovered=False):
        pygame.draw.rect(self.display_surfaces, (200, 200, 200) if hovered else 'brown', rect)
        text_surface = self.font.render(text, True, (0, 0, 0))
        self.display_surfaces.blit(text_surface, text_surface.get_rect(center=rect.center))

    def draw_enemy_counter(self):
        self.draw_button(pygame.Rect(10, 10, 260, 50), f'Enemies left: {len(self.enemy_sprites)}/{self.total_enemies}')

    def draw_win_screen(self):
        width = self.display_surfaces.get_width()
        title = self.title_font.render('You Win', True, (255, 0, 0))
        self.display_surfaces.blit(title, title.get_rect(center=(width // 2, 100)))

        button = self.win_button
        button.hovered = button.rect.collidepoint(pygame.mouse.get_pos())
        self.draw_button(button.rect, button.text, button.hovered)

        message = self.message_font.render(f'You beat all {self.total_enemies} enemies', True, (0, 0, 0))
        self.display_surfaces.blit(message, message.get_rect(midbottom=(width // 2, button.rect.top - 12)))
        
    def check_collision(self):
        # Check collision between player and enemy sprites
        enemy_collisions = pygame.sprite.spritecollide(self.player, self.enemy_sprites, False)
        if enemy_collisions:
            self.start_battle(enemy_collisions[0])

    def start_battle(self, enemy):
        self.battle_enemy = enemy
        battle = Battle(self.player_image, enemy.image_path, self.player_health)
        self.battle_screen = BattleScreen(battle, self.map_image, self.player_image, enemy.image_path, enemy.rect.center)
        music.play(music.BATTLE_MUSIC)

    def handle_event(self, event):
        # Returns 'finished' when the player leaves the win screen
        if self.is_finished():
            clicked = event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.win_button.rect.collidepoint(event.pos)
            pressed_enter = event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER)
            return 'finished' if clicked or pressed_enter else None

        # Returns 'won' or 'lost' when the player leaves the battle screen
        if self.battle_screen and self.battle_screen.handle_event(event):
            result = self.battle_screen.battle.result
            if result == 'won':
                self.battle_enemy.disappear()
            self.battle_screen = None
            self.battle_enemy = None
            music.play(music.MAIN_MUSIC)
            return result
        return None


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