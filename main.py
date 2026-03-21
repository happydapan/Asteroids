import pygame
from constants import *
from logger import log_state

VERSION = pygame.version.ver

def main():
    #whatever had to be typed at first
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
# now the game starts?... im confussed
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

#---FPS clock
    FPS_clock = pygame.time.Clock()
    global dt 
    dt = 0


#infinite loop:  
    GAME = "ON"
    while GAME == "ON":   
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:    #will make X button work
                return
        screen.fill("black")
        pygame.display.flip()
        delta = FPS_clock.tick(60)
        dt = delta/1000
        
        
            
            

            


        if GAME == "OFF":
            break






if __name__ == "__main__":
    main()
