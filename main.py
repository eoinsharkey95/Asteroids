import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS, LINE_WIDTH
from logger import log_state
from player import Player

def main():
    pygame.init()               # Initialize all imported pygame modules
    clock = pygame.time.Clock() # Create a clock object to manage the frame rate
    dt = 0                      # variable for time between frames

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)  # Create a player instance at the center of the screen

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}") 
    print(f"Screen height: {SCREEN_HEIGHT}")

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:   # Handle window close event
                return
        
        screen.fill((0, 0, 0))              # Clear the screen with black

        player.update(dt)                   # Update the player's state
        player.draw(screen)                 # Draw the player on the screen

        milliseconds = clock.tick(60)       # Limit the frame rate to 60 FPS
        dt = milliseconds / 1000.0          # Get the time since the last tick in seconds
        #print(f"dt = {dt}")

        pygame.display.flip()               # Update the display

    

if __name__ == "__main__":
    main()
