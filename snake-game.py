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
    for event in pygame.event.get():  #check for every user event like mouse click, arrow click etc
        if event.type == pygame.QUIT: #if they click x on the window
            pygame.quit()
            exit()
    pygame.display.update() #refresh game window
    clock.tick(10) #set fps to 10
    


