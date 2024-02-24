import pygame, sys
from settings import *
from characterDino import *
import debug as debug

class Game:
    def __init__(self): 
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH,HEIGHT))
        self.clock = pygame.time.Clock()

        self.dinosaur = Dinosaur(self)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.screen.fill('black')
            self.dinosaur.blitme()
            
            pygame.display.update()
            self.clock.tick(FPS)

if __name__ == '__main__':
        game = Game()
        game.run()


#background_colour = (234, 212, 252) 
#screen = pygame.display.set_mode((300, 300)) 
#pygame.display.set_caption('Dinosaur game') 
#screen.fill(background_colour) 
#pygame.display.flip() 

#running = True  
#while running: 
#    for event in pygame.event.get():      
#        if event.type == pygame.QUIT: 
#            running = False