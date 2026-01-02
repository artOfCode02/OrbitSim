import math
import pygame

# CONSTANTS
G = 6.674e-11 # Universal gravity constant
dt = 0.01 # Time interval

# Earth
M = 5.972e24


class Object:
	def __init__(self, x, y, mass, vx, vy, color):
		# Initialize characteristics
		self.pos = [x, y]
		self.mass = mass
		self.velocity = [vx, vy]
		self.color = color

	def update_pos(self):
		# Add velocity to position
		self.pos[0] += self.velocity[0] * dt
		self.pos[1] += self.velocity[1] * dt

	def display(self, screen, SCREENWIDTH, SCREENHEIGHT):
		origin = SCREENWIDTH / 2, SCREENHEIGHT / 2
		x_corner = self.pos[0] / 1000 + origin[0] - 5
		y_corner = self.pos[1] / 1000 + origin[1] - 5
		square = pygame.Rect(x_corner, y_corner, 10, 10)
		pygame.draw.rect(screen, self.color, square)


def attract(obj1, obj2):
	# Find the x and y differences between the two objects
	dx = obj1.pos[0] - obj2.pos[0]
	dy = obj1.pos[1] - obj2.pos[1]

	# Distance between two objects
	r = math.sqrt(dx**2 + dy**2)

	# Calculate the gravitational force between them
	force = G * (obj1.mass * obj2.mass) / r**2

	# Calculate the angle of the force for one object
	body1_force_angle = abs(180 - math.atan2(dy, dx))
	body2_force_angle = abs(180 - body1_force_angle)

	# Add force to acceleration
	# We do this by splitting the force into its x and y components
	# For a force with magnitude m,
	# <a, b> = <|m|*cos(θ), |m|*sin(θ)>
	# where θ is the force angle
	body1_force = force / obj1.mass
	body1_ax = abs(body1_force) * math.cos(body1_force_angle)
	body1_ay = abs(body1_force) * math.sin(body1_force_angle)

	# Do the same for body 2
	body2_force = force / obj2.mass
	body2_ax = abs(body2_force) * math.cos(body2_force_angle)
	body2_ay = abs(body2_force) * math.sin(body2_force_angle)

	# Add acceleration to velocity
	obj1.velocity[0] += body1_ax * dt
	obj1.velocity[1] += body1_ay * dt

	obj2.velocity[0] += body2_ax * dt
	obj2.velocity[1] += body2_ay * dt
