import pygame, math
from startingMenu import Button
from statsAndMoves import MOVE_NAMES
from settings import FACES_LEFT

ZOOM = 1.5
BUTTON_WIDTH = 300
BUTTON_HEIGHT = 50
BUTTON_SPACING = 10
# Milliseconds between your attack and the enemy hitting back
ENEMY_TURN_DELAY = 2000
# Milliseconds a dino shakes and flashes red after being hit
HIT_ANIMATION_TIME = 400

class BattleScreen:
    def __init__(self, battle, map_image, player_image, enemy_image, enemy_pos):
        self.battle = battle
        self.screen = pygame.display.get_surface()
        width, height = self.screen.get_size()

        self.font = pygame.font.Font(None, 36)
        self.name_font = pygame.font.Font(None, 40)
        self.title_font = pygame.font.Font(None, 100)

        # Where the two dinos stand on screen during the fight
        self.enemy_center = (int(width * 0.65), int(height * 0.38))
        self.player_center = (int(width * 0.35), int(height * 0.58))

        self.background = self.zoomed_map(map_image, enemy_pos)

        self.player_image = pygame.image.load(player_image).convert_alpha()
        self.player_image = pygame.transform.scale(self.player_image, (int(100 * ZOOM), int(100 * ZOOM)))
        if player_image in FACES_LEFT:
            self.player_image = pygame.transform.flip(self.player_image, True, False)

        self.enemy_image = pygame.image.load(enemy_image).convert_alpha()
        self.enemy_image = pygame.transform.scale(self.enemy_image, (int(200 * ZOOM), int(200 * ZOOM)))

        self.buttons = self.make_buttons()
        self.enemy_attack_time = None

        self.player_hit_image = self.red_copy(self.player_image)
        self.enemy_hit_image = self.red_copy(self.enemy_image)
        self.hit_target = None
        self.hit_time = 0
        self.hit_damage = 0

    def red_copy(self, image):
        red = image.copy()
        red.fill((255, 0, 0, 0), special_flags=pygame.BLEND_RGBA_MAX)
        red.set_alpha(140)
        return red

    def zoomed_map(self, map_image, enemy_pos):
        # Crop the map around the enemy, then scale it up to fill the screen
        width, height = self.screen.get_size()
        view = pygame.Surface((int(width / ZOOM), int(height / ZOOM)))
        view.fill('paleturquoise')
        left = enemy_pos[0] - self.enemy_center[0] / ZOOM
        top = enemy_pos[1] - self.enemy_center[1] / ZOOM
        view.blit(map_image, (-left, -top))
        return pygame.transform.scale(view, (width, height))

    def make_buttons(self):
        if self.battle.result == 'won':
            labels = [('Continue', 'done')]
        elif self.battle.result == 'lost':
            labels = [('Back to Menu', 'done')]
        else:
            labels = [(f'{MOVE_NAMES[move]} ({self.battle.moveDamage(move)})', move) for move in (1, 2, 3)]

        # Stacked from the bottom up, same as the main menu
        width, height = self.screen.get_size()
        buttons = []
        y = height - BUTTON_HEIGHT - BUTTON_SPACING
        for text, action in reversed(labels):
            button = Button(text, BUTTON_WIDTH, BUTTON_HEIGHT, 'brown', (200, 200, 200), action)
            button.rect = pygame.Rect(width // 2 - BUTTON_WIDTH // 2, y, BUTTON_WIDTH, BUTTON_HEIGHT)
            buttons.insert(0, button)
            y -= BUTTON_HEIGHT + BUTTON_SPACING
        return buttons

    def choose(self, action):
        # Returns True once the player leaves the battle screen
        if action == 'done':
            return True
        health_before = self.battle.enemy_health.getHealth()
        self.battle.playerAttack(action)
        self.start_hit('enemy', health_before - self.battle.enemy_health.getHealth())
        if self.battle.enemy_turn:
            self.enemy_attack_time = pygame.time.get_ticks() + ENEMY_TURN_DELAY
        if self.battle.result:
            self.buttons = self.make_buttons()
        return False

    def start_hit(self, target, damage):
        if damage > 0:
            self.hit_target = target
            self.hit_time = pygame.time.get_ticks()
            self.hit_damage = damage

    def is_hit(self, target):
        return self.hit_target == target and pygame.time.get_ticks() - self.hit_time < HIT_ANIMATION_TIME

    def shift_timers(self, milliseconds):
        # Called after a pause so the enemy does not attack the moment the game resumes
        if self.enemy_attack_time is not None:
            self.enemy_attack_time += milliseconds
        self.hit_time += milliseconds

    def update(self):
        if self.battle.enemy_turn and pygame.time.get_ticks() >= self.enemy_attack_time:
            health_before = self.battle.player_health.getHealth()
            self.battle.enemyAttack()
            self.start_hit('player', health_before - self.battle.player_health.getHealth())
            if self.battle.result:
                self.buttons = self.make_buttons()

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for button in self.buttons:
                if button.rect.collidepoint(event.pos):
                    return self.choose(button.action)

        elif event.type == pygame.KEYDOWN:
            if self.battle.result and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                return True
            if not self.battle.result and event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                return self.choose(event.key - pygame.K_0)

        return False

    def draw_health(self, name, health, midbottom):
        bar = pygame.Rect(0, 0, 200, 20)
        bar.midbottom = midbottom
        pygame.draw.rect(self.screen, (255, 0, 0), bar)
        green_width = bar.width * health.getHealth() // health.max_health
        pygame.draw.rect(self.screen, 'green', (bar.x, bar.y, green_width, bar.height))

        text = self.name_font.render(f'{name}  HP: {health.getHealth()}/{health.max_health}', True, (0, 0, 0))
        self.screen.blit(text, text.get_rect(midbottom=(bar.centerx, bar.top - 6)))

    def draw_dino(self, image, hit_image, rect, target):
        if not self.is_hit(target):
            self.screen.blit(image, rect)
            return

        # 0 when the hit lands, 1 when the animation is over
        progress = (pygame.time.get_ticks() - self.hit_time) / HIT_ANIMATION_TIME
        shake = int(math.sin(progress * HIT_ANIMATION_TIME / 25) * 12 * (1 - progress))
        shaken = rect.move(shake, 0)
        self.screen.blit(image, shaken)
        if int(progress * HIT_ANIMATION_TIME) // 80 % 2 == 1:
            self.screen.blit(hit_image, shaken)

        damage = self.name_font.render(f'-{self.hit_damage}', True, (255, 0, 0))
        self.screen.blit(damage, damage.get_rect(center=(rect.centerx + 110, rect.centery - 60 - int(60 * progress))))

    def draw(self):
        self.screen.blit(self.background, (0, 0))

        enemy_rect = self.enemy_image.get_rect(center=self.enemy_center)
        if self.battle.result != 'won' or self.is_hit('enemy'):
            self.draw_dino(self.enemy_image, self.enemy_hit_image, enemy_rect, 'enemy')
            if self.battle.result != 'lost':
                # The enemy images have empty space on top, so the bar sits lower
                self.draw_health(self.battle.enemy_name, self.battle.enemy_health, (enemy_rect.centerx, enemy_rect.top + 70))

        player_rect = self.player_image.get_rect(center=self.player_center)
        if self.battle.result != 'lost' or self.is_hit('player'):
            self.draw_dino(self.player_image, self.player_hit_image, player_rect, 'player')
            self.draw_health(self.battle.player_name, self.battle.player_health, (player_rect.centerx, player_rect.top - 6))
        if self.battle.result == 'lost':
            title = self.title_font.render('Game Over', True, (255, 0, 0))
            self.screen.blit(title, title.get_rect(center=(self.screen.get_width() // 2, 100)))

        mouse_pos = pygame.mouse.get_pos()
        for button in self.buttons:
            button.hovered = button.rect.collidepoint(mouse_pos)
            pygame.draw.rect(self.screen, button.hover_color if button.hovered else button.color, button.rect)
            text_surface = self.font.render(button.text, True, (0, 0, 0))
            self.screen.blit(text_surface, text_surface.get_rect(center=button.rect.center))

        message = self.name_font.render(self.battle.message, True, (0, 0, 0))
        self.screen.blit(message, message.get_rect(midbottom=(self.screen.get_width() // 2, self.buttons[0].rect.top - 12)))