import pygame
from sys import exit
import random

rows = 25
cols = rows
tile_size = 25 #size of squares
game_width = tile_size*rows
game_height = tile_size*cols

pygame.init() #needed everytime you use pygame
window = pygame.display.set_mode((game_width,game_height))
pygame.display.set_caption("SNAKE") #title of game
clock = pygame.time.Clock() #needed for frame rate

def get_random(limit):
    return random.randint(0,limit-1)

food = pygame.Rect(get_random(cols),get_random(rows),tile_size,tile_size)
snake =[]
snake.append(pygame.Rect(get_random(cols),get_random(rows),tile_size,tile_size)) #head of snake
snake_velocity= (0,0) #velocity x,velocity y

#game loop
while True:
    for event in pygame.event.get():  #check for every user event like mouse click, arrow click etc
        if event.type == pygame.QUIT: #if they click x on the window
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP,pygame.K_w):
                snake_velocity=(0,-tile_size) #as we move up only
            elif event.key in (pygame.K_DOWN,pygame.K_s):
                snake_velocity=(0,tile_size)
            elif event.key in (pygame.K_LEFT,pygame.K_a):
                snake_velocity=(-tile_size,0)
            elif event.key in (pygame.K_RIGHT,pygame.K_d):
                snake_velocity=(tile_size,0)

    #move
    snake[0].move_ip            
    #draw
    pygame.draw.rect(window,"yellow",food) #what to draw on, colour, what your drawing
    for snake_part in snake:
        pygame.draw.rect(window, "cyan",snake_part)
    pygame.display.update() #refresh game window
    clock.tick(10) #set fps to 10
    


