import pygame
from sys import exit

rows = 25
cols = rows
tile_size = 25 #size of squares
game_width = tile_size*rows
game_height = tile_size*cols

pygame.init() #needed everytime you use pygame
window = pygame.display.set_mode((game_width,game_height))
pygame.display.set_caption("SNAKE") #title of game
clock = pygame.time.Clock() #needed for frame rate

food = pygame.Rect(100,150,tile_size,tile_size)

#game loop
while True:
    for event in pygame.event.get():  #check for every user event like mouse click, arrow click etc
        if event.type == pygame.QUIT: #if they click x on the window
            pygame.quit()
            exit()
    pygame.draw.rect(window,"cyan",food) #what to draw on, colour, what your drawing
    pygame.display.update() #refresh game window
    clock.tick(10) #set fps to 10
    


