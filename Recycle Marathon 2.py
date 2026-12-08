import os
import random
import pygame

WIDTH, HEIGHT = 900, 700
DURATION = 60
WIN_SCORE = 50

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Recycle Marathon 2 - The Upgraded Edition')
clock = pygame.time.Clock()
font = pygame.font.Sysfont('Times New Roman',25)

#the original items are used too. Missing optional items are skipped
recyclable_files = [
    'item1.png','item2.png','item3.png',
    'paper.png','cardboard.png','can.png','glass.png',
    'bottle.png','newspaper.png','crate.png','pencil.png'
]
non_recyclable_files = [
    'plastic.png','plasticbag.png','tissue.png',
    'wrapper.png','diaper.png','ceramic.png','styrofoam.png'
]

recyclable_files = [f for f in recyclable_files if os.path.isfile(f)]
non_recyclable_files = [f for f in non_recyclable_files if os.path.isfile(f)]

def load_image(filename, size):
    image = pygame.image.load(filename).convert.alpha()
    return pygame.transform.smoothscale(image, size)

def draw_background(filename, fallback):
    if os.path.isfile(filename):
        bg = pygame.image.load(filename).convert()
        screen.blit(pygame.transform.scale(bg, (WIDTH, HEIGHT)),(0,0))
    else:
        screen.fill(fallback)




















