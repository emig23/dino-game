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

                    # elif event.key == pygame.K_d:
                    #     self.dinosaur.moving_right = True
                    # elif event.key == pygame.K_a:
                    #     self.dinosaur.moving_left = True
                    # elif event.key == pygame.K_w:
                    #     self.dinosaur.moving_down = True
                    # elif event.key == pygame.K_s:
                    #     self.dinosaur.moving_up = True

            #self.dinosaur.movement()
            #self.dinosaur.blitme()
                # # Keyup events
                # elif event.type == pygame.KEYUP:
                #     if event.key == pygame.K_d:
                #         self.dinosaur.moving_right = False
                #     elif event.key == pygame.K_a:
                #         self.dinosaur.moving_left = False
                #     elif event.key == pygame.K_w:
                #         self.dinosaur.moving_down = False
                #     elif event.key == pygame.K_s:
                #         self.dinosaur.moving_up = False

            #self.dinosaur.movement()
            #self.screen.fill('red')
            #self.dinosaur.blitme()
            
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            #self.dinosaur.movement()
            #self.screen.fill('red')
            #self.dinosaur.blitme()
            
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