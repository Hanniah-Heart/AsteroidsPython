import pygame
from constants import *
from player import *
from logger import log_state

def main():
	pygame.init()
	Clock = pygame.time.Clock()
	dt = 0.0
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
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

		#always call this last
		pygame.display.flip()
		dt = Clock.tick(60) / 1000
		#print(dt)

	#print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	#print(f"Screen width: {SCREEN_WIDTH}")
	#print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
	main()
