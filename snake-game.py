import pygame
from sys import exit
game_width = 500
game_height = 500
pygame.init() #needed everytime you use pygame
window = pygame.display.set_mode((game_width,game_height))
pygame.display.set_caption("SNAKE") #title of game
clock = pygame.display.Clock() #needed for frame rate

#game loop
while True:
    for event in pygame.event.get():
        


