import pygame


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
	containers: tuple[pygame.sprite.Group, ...]

	def __init__(self, x: float, y: float, radius: float) -> None:
		# we will be using this later
		if hasattr(self, "containers"):
			super().__init__(*self.containers)
		else:
			super().__init__()

		self.position: pygame.Vector2 = pygame.Vector2(x, y)
		self.velocity = pygame.Vector2(0, 0)
		self.radius = radius

	def draw(self, screen: pygame.Surface) -> None:
		# must override
		pass

	def update(self, dt: float) -> None:
		# must override
		pass

	def collides_with(self, other):
		# Credit to github.com/thehappyredwolf/asteroids/circleshape.py which gives example from the same course but which the pygame documentation AND boot.dev both fail to acknowledge: the vector requested by distance_to can be two positions instead (which makes sense but I assumed that'd be against the syntax)
		distance = pygame.math.Vector2.distance_to(self.position, other.position)
		return distance <= (self.radius + other.radius)
