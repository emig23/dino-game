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
        # Calculate the center of the screen
        screen_width, screen_height = screen_info.current_w, screen_info.current_h
        center_x = screen_width // 2
        center_y = screen_height // 2

        # Calculate x-coordinate for centering the button
        self.rect = pygame.Rect(center_x - (self.width // 2), center_y - (self.height // 2), self.width, self.height)

# Initialize Pygame video system
pygame.init()

start_button = Button("Start Game", 200, 50, 'white', (200, 200, 200), "start")
settings_button = Button("Settings", 200, 50, 'white', (200, 200, 200), "settings")
exit_button = Button("Exit Game", 200, 50, 'white', (200, 200, 200), "exit game")

# Get screen dimensions
screen_info = pygame.display.Info()

# Set the rect for each button using screen_info
for button in [start_button, settings_button, exit_button]:
    button.set_rect_centered(screen_info)

button_spacing = 10
start_button.set_rect_centered(screen_info)
settings_button.set_rect_centered(screen_info)
settings_button.rect.y += start_button.rect.height + button_spacing
exit_button.set_rect_centered(screen_info)
exit_button.rect.y += start_button.rect.height + settings_button.rect.height + 2 * button_spacing

buttons = [start_button, settings_button, exit_button]
