import pygame, sys
from settings import *
from characterDino import *
from startingMenu import buttons
from mechanics import *
import debug as debug
from level import Level

game_fight = False

class Game:
    def __init__(self): 
        pygame.init()
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        pygame.display.set_caption('Dino Game')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)

        self.starting_menu = True
        self.level = Level()

    def run(self):
        while True:
            if self.starting_menu:
                self.run_starting_menu()
            else:
                self.run_game()

    def run_starting_menu(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEMOTION:
                for button in buttons:
                    button.hovered = button.rect.collidepoint(event.pos)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                for button in buttons:
                    if button.hovered:
                        if button.action == "start":
                            print("start game")
                            self.starting_menu = False
                            self.run_game()
                        elif button.action == "settings":
                            print("settings")
                        elif button.action == "exit game":
                            pygame.quit()
                            sys.exit()

        for button in buttons:
            pygame.draw.rect(self.screen, button.hover_color if button.hovered else button.color, button.rect)
            text_surface = self.font.render(button.text, True, (0,0,0))
            text_rect = text_surface.get_rect(center = button.rect.center)
            self.screen.blit(text_surface, text_rect)
        
        pygame.display.update()
        self.clock.tick(FPS)

    def run_game(self):
        dt = self.clock.tick() / 1000
        self.level.run(dt)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Handle other game events as needed
                
        # Update other game logic and drawing here
                
        pygame.display.update()
        self.clock.tick(FPS)
            

if __name__ == '__main__':
        game = Game()
        game.run()