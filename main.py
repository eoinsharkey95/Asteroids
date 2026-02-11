import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from counter import Counter
from flashingtext import FlashingText

def main():
    pygame.init()               # Initialize all imported pygame modules
    clock = pygame.time.Clock() # Create a clock object to manage the frame rate
    dt = 0                      # variable for time between frames
    dt_lives = 0                        # variable for immunity time

    updatable = pygame.sprite.Group()     # Create an empty group for updatable sprites
    drawable = pygame.sprite.Group()      # Create an empty group for drawable sprites
    asteroids = pygame.sprite.Group()     # Create an empty group for asteroid sprites
    shots = pygame.sprite.Group()         # Create an empty group for shot sprites

    Player.containers = (updatable, drawable)               # Add the Player class to the groups
    Asteroid.containers = (asteroids, updatable, drawable)  # Add the Asteroid class to respective groups
    AsteroidField.containers = (updatable)                  # Add the AsteroidField class to the updatable group
    Shot.containers = (shots, updatable, drawable)          # Add the Shot class to the respective groups
    Counter.containers = (drawable)                         # Add UI Features class to respective groups
    FlashingText.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)    # Create a player instance at the center of the screen
    asteroid_field = AsteroidField()                        # Create an instance of the AsteroidField class 
    score = Counter(                                        # Create an instance of the scoreboard and initialise
        SCREEN_WIDTH - BOX_WIDTH / 2 - EDGE_OFFSET,
        SCREEN_HEIGHT - BOX_HEIGHT / 2 - EDGE_OFFSET,
        "SCORE", 0
    )                                       
    lives = Counter(                                        # Create an instance of the Life counter and initialise
        SCREEN_WIDTH - BOX_WIDTH / 2 - EDGE_OFFSET,
        SCREEN_HEIGHT - 3* BOX_HEIGHT / 2 - 2 * EDGE_OFFSET,
        "LIVES", 3
    )
    immunity = FlashingText(                                # Create an instance of the Immunity alert
        SCREEN_WIDTH / 2,
        SCREEN_HEIGHT / 2,
        "Immune", 0.1, IMMUNITY_TIME)
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # Create a window with the specified width and height
   

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}") 
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:                       # Handle window close event
                return
            elif pygame.key.get_pressed()[pygame.K_ESCAPE]:     # Handle escape key press event
                return

        screen.fill((0, 0, 0))                  # Clear the screen with black

        updatable.update(dt)                    # Update the updatables group members state
        for asteroid in asteroids:              # Check for collisions between the player and each asteroid
            if player.collides_with(asteroid):
                if dt_lives < 0:
                    log_event("player_hit")
                    if lives.number > 1:
                        lives.decrease()
                        dt_lives = IMMUNITY_TIME
                        immunity.activate()
                    else:
                        print(f"Game over! Score was {score.message}")
                        sys.exit()                      # Exit the game if a collision is detected
            
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()            # Remove the asteroid from all groups
                    score.increase()            # Adds to the score
                    shot.kill()                 # Remove the shot from all groups
        for drawables in drawable:              # Iterate through the drawables group
            drawables.draw(screen)              # Draw each group member on the screen

        milliseconds = clock.tick(60)           # Limit the frame rate to 60 FPS
        dt = milliseconds / 1000.0              # Get the time since the last tick in seconds
        dt_lives -= dt                          # Update immunity counter
        pygame.display.flip()                   # Update the display

    

if __name__ == "__main__":
    main()
