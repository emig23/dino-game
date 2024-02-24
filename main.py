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
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_d:
                        self.dinosaur.move_right()
                    elif event.key == pygame.K_a:
                        self.dinosaur.move_left()
                    elif event.key == pygame.K_w:
                        self.dinosaur.move_up()
                    elif event.key == pygame.K_s:
                        self.dinosaur.move_down()

            self.screen.fill('red')
            self.dinosaur.blitme()
            
            pygame.display.update()
            self.clock.tick(FPS)

if __name__ == '__main__':
        game = Game()
        game.run()