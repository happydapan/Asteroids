import pygame
from constants import *
from logger import log_state
from player import *
from asteroid import *
from asteroidfield import *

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

# ---the groupies!! before the player object instance is created?
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()


    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)



# initiate object player???
    x= SCREEN_WIDTH/2
    y= SCREEN_HEIGHT/2
    player = Player(x, y)

# create Asteroid field object?
    field= AsteroidField()




#infinite loop:  
    GAME = "ON"
    while GAME == "ON":   
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:    #will make X button work
                return
        screen.fill("black")
         
        for draw in drawable:
            draw.draw(screen)
        updatable.update(dt)

        pygame.display.flip()
        delta = FPS_clock.tick(60)
        dt = delta/1000
        
        
            
            

            


        if GAME == "OFF":
            break






if __name__ == "__main__":
    main()
