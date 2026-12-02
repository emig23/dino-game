import pygame

MAIN_MUSIC = 'music/Jurassic Park.mp3'
BATTLE_MUSIC = 'music/FightingMusic.mp3'

# Shared so every track uses the volume set in the pause menu
volume = 0.5

def play(path):
    pygame.mixer.music.load(path)
    pygame.mixer.music.set_volume(volume)
    pygame.mixer.music.play(-1)

def set_volume(value):
    global volume
    volume = min(1.0, max(0.0, value))
    pygame.mixer.music.set_volume(volume)