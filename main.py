import pygame, sys
from settings import *
from characterDino import *
import debug as debug
import mechanics
from level import Level

game_fight = False

class Game:
    def __init__(self): 
        pygame.init()
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        pygame.display.set_caption('Dino Game')
        self.clock = pygame.time.Clock()
        #self.dinosaur = Dinosaur(self)
        self.level = Level()

    def run(self):
        #load buttons
        button1 = pygame.image.load('images/Testing Block.png')
        button2 = pygame.image.load('images/Testing Block.png')
        
            
        #making button instances
        button1 = mechanics.button(100, 100, button1, 1)
        button2 = mechanics.button(100, 200, button2, 1)
        
        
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
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            if button1.draw(self.screen):
                print("Hello")
            if button2.draw(self.screen):
                pygame.quit()
                sys.exit()
            
            dt = self.clock.tick() / 1000
            self.level.run(dt)
            pygame.display.update()
            self.clock.tick(FPS)

if __name__ == '__main__':
        game = Game()
        game.run()