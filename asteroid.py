from circleshape import *
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
	def __init__(self, x: float, y: float, radius: float) -> None:
		super().__init__(x, y, radius)

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt: float):
		self.position += self.velocity * dt

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		log_event("asteroid_split")
		newRadius = self.radius - ASTEROID_MIN_RADIUS
		rotA = random.uniform(20.0, 50.0)

		rotedA = (self.velocity.rotate(rotA))*1.2
		rotedB = (self.velocity.rotate(-rotA))*1.2
		a = Asteroid(self.position[0], self.position[1], newRadius)
		a.velocity = rotedA
		b = Asteroid(self.position[0], self.position[1], newRadius)
		b.velocity = rotedB
