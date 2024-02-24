import pygame 

background_colour = (0, 0, 0) 
screen = pygame.display.set_mode((1500, 700)) 
pygame.display.set_caption('Dinosaur game') 
screen.fill(background_colour) 
pygame.display.flip() 

running = True  
while running: 
    for event in pygame.event.get():      
        if event.type == pygame.QUIT: 
            running = False