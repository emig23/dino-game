import pygame, sys, math
from settings import *
from characterDino import *
from enemyDino import *
from startingMenu import *
from statsAndMoves import *
import debug as debug
from level import Level

class Game:
    def __init__(self): 
        pygame.init()
        pygame.mixer.init()

        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        pygame.display.set_caption('Dino Game')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)

        self.starting_menu = True
        self.game_fight = False
        self.character_select = False
        self.level = Level()

        self.main_menu_image = pygame.image.load("images/FinalVolcano.png").convert_alpha()
        self.main_menu_image = pygame.transform.scale(self.main_menu_image, (self.screen.get_width(), self.screen.get_height()))
        self.main_menu_rect = self.main_menu_image.get_rect(center=self.screen.get_rect().center)

        self.title_image = pygame.image.load("images/title.png").convert_alpha()
        self.title_image = pygame.transform.scale(self.title_image, (750, 300))
        self.title_rect = self.title_image.get_rect(midtop=self.screen.get_rect().midtop)

        # Music
        pygame.mixer.music.load('music/Jurassic Park.mp3')
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)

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
                            self.starting_menu = False
                            self.run_character_select()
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
        
    # This function would've pulled up the attacking menu, but it's not working properly however, the buttons are show up the game 
    # is not responding to the clicks on the buttons or returning to it after the attack menu is closed instead we just had 
    # the enemies get defeated when our character touches them    
    def run_attacking_menu(self):
        self.game_fight = True
        #self.enemy.DinoHealth()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEMOTION:
                for button in attackButtons:
                    button.hovered = button.rect.collidepoint(event.pos)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                
                for button in attackButtons:
                    if button.hovered:
                        if button.action == "attacka1":
                            #self.typeatt = self.typeatt.getattack(1)
                            #self.enemy.changeHealth(self.typeatt)
                            #self.game_fight = False  
                            print("Tackle")                    
                            #return 0
                        elif button.action == "attackb2":
                            #self.typeatt = self.typeatt.getattack(2)
                            #self.enemy.changeHealth(self.typeatt)
                            print("Bite")
                            #self.game_fight = False                           
                            #return 0
                        elif button.action == "attackc3":
                            #self.typeatt = self.typeatt.getattack(3)
                            #self.enemy.changeHealth(self.typeatt)
                            print("Backhand")
                            #self.game_fight = False                            
                            #return 0

            
        for button in attackButtons:
            pygame.draw.rect(self.screen, button.hover_color if button.hovered else button.color, button.rect)
            text_surface = self.font.render(button.text, True, (0,0,0))
            text_rect = text_surface.get_rect(center = button.rect.center)
            self.screen.blit(text_surface, text_rect)
            
        pygame.display.update()
        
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

        # Initialize initial_position
        initial_position = None

        # Initialize selected_bird outside the loop
        selected_bird = None
        player_group = pygame.sprite.Group()  # Initialize player_group outside the loop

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

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_x, mouse_y = pygame.mouse.get_pos()

                    # Check if the mouse click is within the radius of each circle
                    if self.is_inside_circle(mouse_x, mouse_y, center_circle_center, center_circle_radius):
                        selected_bird = 'images/BigBird.png'
                        print("Picked Big Bird")
                        initial_position = big_bird_rect.center  # Set initial_position
                        self.run()
                    elif self.is_inside_circle(mouse_x, mouse_y, left_circle_center, side_circle_radius):
                        selected_bird = 'images/ArmoredBird.png'
                        print("Picked Armored Bird")
                        initial_position = armored_bird_rect.center  # Set initial_position
                        self.run()
                    elif self.is_inside_circle(mouse_x, mouse_y, right_circle_center, side_circle_radius):
                        selected_bird = 'images/AttackBird.png'
                        print("Picked Strong Bird")
                        initial_position = strong_bird_rect.center  # Set initial_position
                        self.run()

            if selected_bird:
                player = Player(initial_position, player_group, selected_bird)

            self.screen.fill((0, 0, 0))

            # Draw the circles
            pygame.draw.circle(self.screen, (255, 255, 255), center_circle_center, center_circle_radius)
            pygame.draw.circle(self.screen, (255, 255, 255), left_circle_center, side_circle_radius)
            pygame.draw.circle(self.screen, (255, 255, 255), right_circle_center, side_circle_radius)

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
        dt = self.clock.tick() / 1000
        self.level.run(dt)

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                if event.type == pygame.MOUSEMOTION:
                    for button in attackButtons:
                        button.hovered = button.rect.collidepoint(event.pos)
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    for button in attackButtons:
                        if button.hovered:
                            if button.action == "attacka1":
                                print("Tackle")
                            elif button.action == "attackb2":
                                print("Bite")
                            elif button.action == "attackc3":
                                print("Backhand")   


            # Handle other game events as needed
                
        # Update other game logic and drawing here; check if in fight mode (fight not included)

        if self.game_fight == False:        
            pygame.display.update()
        else:
            pass
           # for event in pygame.event.get():
            #    if event.type == pygame.MOUSEMOTION:
             #       for button in buttons:
              #          button.hovered = button.rect.collidepoint(event.pos)

               # elif event.type == pygame.MOUSEBUTTONDOWN:
                #    for button in attackButtons:
                 #       if button.hovered:
                  #          if button.action == "attack1":
                   #             print("Tackle")
                    #        elif button.action == "attack2":
                     #           print("Bite")
                      #      elif button.action == "attack3":
                       #         print("Backhand")   
                   # self.game_fight = False
                
if __name__ == '__main__':
        game = Game()
        game.run()
        pygame.mixer.music.stop()
        pygame.quit()
        sys.exit() 