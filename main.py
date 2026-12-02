import pygame, sys, math
from settings import *
from startingMenu import *
from level import Level
from pause import PauseMenu
import music

class Game:
    def __init__(self): 
        pygame.init()
        pygame.mixer.init()

        # (0, 0) uses the monitor's real resolution
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        pygame.display.set_caption('Dino Game')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)

        self.starting_menu = True
        # Built after the player picks a dino
        self.level = None
        self.pause_menu = PauseMenu()
        self.paused = False
        self.paused_at = 0

        self.main_menu_image = pygame.image.load("images/FinalVolcano.png").convert_alpha()
        self.main_menu_image = pygame.transform.scale(self.main_menu_image, (self.screen.get_width(), self.screen.get_height()))
        self.main_menu_rect = self.main_menu_image.get_rect(center=self.screen.get_rect().center)

        self.title_image = pygame.image.load("images/Title.png").convert_alpha()
        self.title_image = pygame.transform.scale(self.title_image, (750, 300))
        self.title_rect = self.title_image.get_rect(midtop=self.screen.get_rect().midtop)

        # Music
        music.play(music.MAIN_MUSIC)

    def run(self):
        while True:
            if self.starting_menu:
                self.run_starting_menu()
            else:
                self.run_game()

    def run_starting_menu(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEMOTION:
                for button in buttons:
                    button.hovered = button.rect.collidepoint(event.pos)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                for button in buttons:
                    if button.hovered:
                        if button.action == "start":
                            self.starting_menu = False
                            self.run_character_select()
                            return
                        elif button.action == "settings":
                            print("settings")
                        elif button.action == "exit game":
                            pygame.quit()
                            sys.exit()
                            
        self.screen.blit(self.main_menu_image, self.main_menu_rect)
        self.screen.blit(self.title_image, self.title_rect)

        for button in buttons:
            pygame.draw.rect(self.screen, button.hover_color if button.hovered else button.color, button.rect)
            text_surface = self.font.render(button.text, True, (0,0,0))
            text_rect = text_surface.get_rect(center = button.rect.center)
            self.screen.blit(text_surface, text_rect)
        
        pygame.display.update()
        self.clock.tick(FPS)
        
    def run_character_select(self):
        center_circle_radius = 200
        side_circle_radius = 200
        circle_spacing = 500

        center_circle_center = (self.screen.get_width() // 2, self.screen.get_height() // 2)
        left_circle_center = (center_circle_center[0] - circle_spacing, center_circle_center[1])
        right_circle_center = (center_circle_center[0] + circle_spacing, center_circle_center[1])

        font = pygame.font.Font(None, 100)
        text = font.render("Select Dinosaur", True, (255, 0, 0))
        text_rect = text.get_rect(center=(self.screen.get_width() // 2, 100))

        # Move these declarations outside the loop
        big_bird_image = pygame.image.load('images/BigBird.png')
        armored_bird_image = pygame.image.load('images/ArmoredBird.png')
        strong_bird_image = pygame.image.load('images/AttackBird.png')

        # Set initial positions outside the loop
        big_bird_rect = big_bird_image.get_rect()
        big_bird_rect.center = center_circle_center

        armored_bird_rect = armored_bird_image.get_rect()
        armored_bird_rect.center = left_circle_center

        strong_bird_rect = strong_bird_image.get_rect()
        strong_bird_rect.center = right_circle_center

        name_font = pygame.font.Font(None, 40)

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_x, mouse_y = pygame.mouse.get_pos()

                    # Check if the mouse click is within the radius of each circle
                    if self.is_inside_circle(mouse_x, mouse_y, center_circle_center, center_circle_radius):
                        selected_bird = 'images/BigBird.png'
                        print("Picked Big Bird")
                        self.level = Level(selected_bird)
                        return
                    elif self.is_inside_circle(mouse_x, mouse_y, left_circle_center, side_circle_radius):
                        selected_bird = 'images/ArmoredBird.png'
                        print("Picked Armored Bird")
                        self.level = Level(selected_bird)
                        return
                    elif self.is_inside_circle(mouse_x, mouse_y, right_circle_center, side_circle_radius):
                        selected_bird = 'images/AttackBird.png'
                        print("Picked Strong Bird")
                        self.level = Level(selected_bird)
                        return

            self.screen.fill((0, 0, 0))

            # Draw the circles
            pygame.draw.circle(self.screen, ('brown'), center_circle_center, center_circle_radius)
            pygame.draw.circle(self.screen, ('brown'), left_circle_center, side_circle_radius)
            pygame.draw.circle(self.screen, ('brown'), right_circle_center, side_circle_radius)

            self.screen.blit(name_font.render("Big Bird", True, (255, 0, 0)), (center_circle_center[0] - 50, center_circle_center[1] + center_circle_radius + 10))
            self.screen.blit(name_font.render("Jakapil 'TOUGH' Kaniukura", True, (255, 0, 0)), (left_circle_center[0]-165, left_circle_center[1] + side_circle_radius + 10))
            self.screen.blit(name_font.render("Psittacosaurus 'STRONG' Gobiensis", True, (255, 0, 0)), (right_circle_center[0] - 250, right_circle_center[1] + side_circle_radius + 10))


            self.screen.blit(text, text_rect)  # Draw the text
            self.screen.blit(big_bird_image, big_bird_rect)  # Draw Big Bird
            self.screen.blit(armored_bird_image, armored_bird_rect)  # Draw Armored Bird
            self.screen.blit(strong_bird_image, strong_bird_rect)  # Draw Strong Bird

            pygame.display.update()
            self.clock.tick(60)


    def is_inside_circle(self, x, y, circle_center, circle_radius):
        distance = math.sqrt((x - circle_center[0]) ** 2 + (y - circle_center[1]) ** 2)
        return distance <= circle_radius

    def run_game(self):
        dt = self.clock.tick(FPS) / 1000
        if self.paused:
            self.run_pause_menu()
            return

        self.level.run(dt)
        if not self.level.is_finished():
            self.pause_menu.draw_pause_button()

        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_q):
                pygame.quit()
                sys.exit()
            pressed_escape = event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            if pressed_escape or (not self.level.is_finished() and self.pause_menu.pause_clicked(event)):
                self.pause_menu.open()
                self.paused = True
                self.paused_at = pygame.time.get_ticks()
                break
            # Clicks and keys for the battle and win screens
            if self.level.handle_event(event) in ('lost', 'finished'):
                # Game over or all enemies beaten: start again from the main menu
                self.level = None
                self.starting_menu = True
                for button in buttons:
                    button.hovered = False
                return

        pygame.display.update()

    def run_pause_menu(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            action = self.pause_menu.handle_event(event)
            if action == 'exit':
                pygame.quit()
                sys.exit()
            if action == 'resume':
                self.paused = False
                if self.level.battle_screen:
                    self.level.battle_screen.shift_timers(pygame.time.get_ticks() - self.paused_at)
                return

        self.pause_menu.draw()
        pygame.display.update()
                
if __name__ == '__main__':
        game = Game()
        game.run()
        pygame.mixer.music.stop()
        pygame.quit()
        sys.exit()