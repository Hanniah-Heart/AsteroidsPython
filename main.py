import pygame
from constants import *
from player import *
from logger import log_state
from logger import log_event
from asteroidfield import *
from shot import Shot
import sys

def main():
	pygame.init()
	Clock = pygame.time.Clock()
	dt = 0.0
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	Shot.containers = (shots, drawable, updatable)

	asteroidField = AsteroidField()
	player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		updatable.update(dt)
		for e in drawable:
			e.draw(screen)
		for e in asteroids:
			if e.collides_with(player):
				log_event("player_hit")
				print("Game over!")
				sys.exit()
			for f in shots:
				if e.collides_with(f):
					log_event("asteroid_shot")
					f.kill()
					e.split()

		#always call this last
		pygame.display.flip()
		dt = Clock.tick(60) / 1000
		#print(dt)

	#print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	#print(f"Screen width: {SCREEN_WIDTH}")
	#print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
	main()
