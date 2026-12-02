import pygame
from startingMenu import Button
import music

class PauseMenu:
    def __init__(self):
        self.screen = pygame.display.get_surface()
        width, height = self.screen.get_size()
        self.font = pygame.font.Font(None, 36)
        self.label_font = pygame.font.Font(None, 40)
        self.title_font = pygame.font.Font(None, 100)

        self.pause_button = Button('Pause', 120, 50, 'brown', (200, 200, 200), 'pause')
        self.pause_button.rect = pygame.Rect(width - 130, 10, 120, 50)

        self.box = pygame.Rect(0, 0, 600, 420)
        self.box.center = (width // 2, height // 2)
        self.track = pygame.Rect(0, 0, 400, 20)
        self.track.midtop = (self.box.centerx, self.box.top + 180)
        self.dragging = False

        self.buttons = []
        for i, (text, action) in enumerate([('Resume', 'resume'), ('Exit Game', 'exit')]):
            button = Button(text, 300, 50, 'brown', (200, 200, 200), action)
            button.rect = pygame.Rect(self.box.centerx - 150, self.box.top + 250 + i * 60, 300, 50)
            self.buttons.append(button)

        # A still picture of the game, drawn behind the menu while paused
        self.background = None

    def draw_button(self, button):
        button.hovered = button.rect.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(self.screen, button.hover_color if button.hovered else button.color, button.rect)
        text = self.font.render(button.text, True, (0, 0, 0))
        self.screen.blit(text, text.get_rect(center=button.rect.center))

    def draw_pause_button(self):
        self.draw_button(self.pause_button)

    def pause_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.pause_button.rect.collidepoint(event.pos)

    def open(self):
        self.background = self.screen.copy()
        self.dragging = False

    def set_volume_from_mouse(self, x):
        music.set_volume((x - self.track.left) / self.track.width)

    def handle_event(self, event):
        # Returns 'resume' or 'exit' when the player picks one
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return 'resume'

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            # The slider is thin, so the clickable area is a bit taller than it looks
            if self.track.inflate(20, 30).collidepoint(event.pos):
                self.dragging = True
                self.set_volume_from_mouse(event.pos[0])
            for button in self.buttons:
                if button.rect.collidepoint(event.pos):
                    return button.action

        elif event.type == pygame.MOUSEMOTION and self.dragging:
            self.set_volume_from_mouse(event.pos[0])

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False

        return None

    def draw(self):
        self.screen.blit(self.background, (0, 0))
        pygame.draw.rect(self.screen, (0, 0, 0), self.box)

        title = self.title_font.render('Paused', True, (255, 0, 0))
        self.screen.blit(title, title.get_rect(midtop=(self.box.centerx, self.box.top + 30)))

        label = self.label_font.render(f'Volume: {round(music.volume * 100)}%', True, (255, 0, 0))
        self.screen.blit(label, label.get_rect(midtop=(self.box.centerx, self.box.top + 130)))

        pygame.draw.rect(self.screen, (200, 200, 200), self.track)
        filled = int(self.track.width * music.volume)
        pygame.draw.rect(self.screen, 'brown', (self.track.x, self.track.y, filled, self.track.height))
        knob = pygame.Rect(0, 0, 20, 40)
        knob.center = (self.track.x + filled, self.track.centery)
        pygame.draw.rect(self.screen, (255, 255, 255), knob)

        for button in self.buttons:
            self.draw_button(button)