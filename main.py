import sys
import pygame
import constants
import player
from logger import log_state , log_event
import asteroid
import asteroidfield
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    pygame.init()
    
    #Initialize Variables
    dt = 0

    #Initialize Objects
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    #Initialize Containers
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #Assign Containers
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)

    #Create Objects
    field = asteroidfield.AsteroidField()
    ship = player.Player((constants.SCREEN_WIDTH / 2), (constants.SCREEN_HEIGHT / 2), constants.PLAYER_RADIUS)

    #Game Loop
    game_running = True
    while game_running:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        
        for thing in updatable:
            thing.update(dt)
        
        for thing in asteroids:
            if thing.collides_with(ship):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(thing):
                    log_event("asteroid_shot")
                    shot.kill()
                    thing.split()

        for thing in drawable:
            thing.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000
    

if __name__ == "__main__":
    main()
