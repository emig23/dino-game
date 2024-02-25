import pygame

class Button:
    def __init__(self, text, width, height, color, hover_color, action, screen_info=None):
        self.text = text
        self.width = width
        self.height = height
        self.color = color
        self.hover_color = hover_color
        self.action = action
        self.hovered = False

        if screen_info:
            self.set_rect_centered(screen_info)

    def set_rect_centered(self, screen_info):
        # center of the screen
        screen_width, screen_height = screen_info.current_w, screen_info.current_h
        center_x = screen_width // 2
        center_y = screen_height // 2

        # x-coordinate for centering the button
        self.rect = pygame.Rect(center_x - (self.width // 2), center_y - (self.height // 2), self.width, self.height)

pygame.init()
screen_info = pygame.display.Info()

button_spacing = 10
button_height = 50

start_button = Button("Start Game", 600, button_height, 'brown', (200, 200, 200), "start", screen_info)
settings_button = Button("Settings", 600, button_height, 'brown', (200, 200, 200), "settings", screen_info)
exit_button = Button("Exit Game", 600, button_height, 'brown', (200, 200, 200), "exit game", screen_info)

start_button.set_rect_centered(screen_info)

exit_button.rect.centery = screen_info.current_h - button_height - button_spacing
settings_button.rect.centery = exit_button.rect.centery - button_height - button_spacing

start_button.rect.centery = settings_button.rect.centery - button_height - button_spacing
buttons = [start_button, settings_button, exit_button]

attack1 = Button("Tackle", 100, button_height, 'brown', (200, 200, 200), "attacka1", screen_info)
attack2 = Button("Bite", 100, button_height, 'brown', (200, 200, 200), "attackb2", screen_info)
attack3 = Button("BackHand", 100, button_height, 'brown', (200, 200, 200), "attackc3", screen_info)

attack1.set_rect_centered(screen_info)

attack3.rect.centery = screen_info.current_h - button_height - button_spacing
attack2.rect.centery = attack3.rect.centery - button_height - button_spacing

attack1.rect.centery = attack2.rect.centery - button_height - button_spacing

attackButtons = [attack1, attack2, attack3]

