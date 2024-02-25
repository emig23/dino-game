import pygame

class Button:
    def __init__(self, text, x, y, width, height, color, hover_color, action):
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.hover_color = hover_color
        self.action = action
        self.hovered = False

start_button = Button("Start Game", 300, 200, 200, 50, 'white', (200, 200, 200), "start")
settings_button = Button("Settings", 300, 270, 200, 50, 'white', (200, 200, 200), "settings")
exit_button = Button("Exit Game", 300, 340, 200, 50, 'white', (200, 200, 200), "exit game")

buttons = [start_button, settings_button, exit_button]