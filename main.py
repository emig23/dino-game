import pygame, sys
from settings import *
from characterDino import *
import debug as debug

class Game:
    def __init__(self): 
        pygame.init()
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        pygame.display.set_caption('Dino Game')
        self.clock = pygame.time.Clock()
        self.dinosaur = Dinosaur(self)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                # Keydown events
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()
                    elif event.key == pygame.K_d:
                        self.dinosaur.moving_right = True
                    elif event.key == pygame.K_a:
                        self.dinosaur.moving_left = True
                    elif event.key == pygame.K_w:
                        self.dinosaur.moving_down = True
                    elif event.key == pygame.K_s:
                        self.dinosaur.moving_up = True

                # Keyup events
                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_d:
                        self.dinosaur.moving_right = False
                    elif event.key == pygame.K_a:
                        self.dinosaur.moving_left = False
                    elif event.key == pygame.K_w:
                        self.dinosaur.moving_down = False
                    elif event.key == pygame.K_s:
                        self.dinosaur.moving_up = False

            self.dinosaur.movement()
            self.screen.fill('red')
            self.dinosaur.blitme()
            
            pygame.display.update()
            self.clock.tick(FPS)

if __name__ == '__main__':
        game = Game()
        game.run()