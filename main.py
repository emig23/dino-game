import pygame, sys
from settings import *
from characterDino import *
import debug as debug

class Game:
    def __init__(self): 
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption('Dino Game')
        self.clock = pygame.time.Clock()
        self.dinosaur = Dinosaur(self)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                # Key down events
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_d:
                        self.dinosaur.moving_right = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a:
                        self.dinosaur.moving_left = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_w:
                        self.dinosaur.moving_up = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_s:
                        self.dinosaur.moving_down = True

                # Keyup events
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_d:
                        self.dinosaur.moving_right = False

                if event.type == pygame.KEYUP:
                    if event.type == pygame.K_a:
                        self.dinosaur.moving_left = False

                if event.type == pygame.KEYUP:
                    if event.type == pygame.K_w:
                        self.dinosaur.moving_up = False
                    
                if event.type == pygame.KEYUP:
                    if event.type == pygame.K_s:
                        self.dinosaur.moving_down = False

            self.dinosaur.movement()
            self.screen.fill('red')
            self.dinosaur.blitme()
            
            pygame.display.update()
            self.clock.tick(FPS)

if __name__ == '__main__':
        game = Game()
        game.run()