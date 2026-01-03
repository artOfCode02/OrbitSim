import math
import pygame

# CONSTANTS
G = 6.6743e-11 # Universal gravity constant
dt = 10 # Time interval

# Earth
M = 5.972e24


class Object:
	def __init__(self, x, y, z, mass, vx, vy, vz, color):
		# Initialize characteristics
		self.pos = [x, y, z]
		self.mass = mass
		self.velocity = [vx, vy, vz]
		self.color = color

	def update_pos(self):
		# Add velocity to position
		self.pos[0] += self.velocity[0] * dt
		self.pos[1] += self.velocity[1] * dt
		self.pos[2] += self.velocity[2] * dt


	def display(self, screen, SCREENWIDTH, SCREENHEIGHT):
		origin = SCREENWIDTH / 2, SCREENHEIGHT / 2
		scale = self.pos[2] / 100000 + 5
		x_corner = self.pos[0] / 100000 + origin[0] - scale
		y_corner = self.pos[1] / 100000 + origin[1] - scale
		square = pygame.Rect(x_corner, y_corner, 2 * scale, 2 * scale)
		pygame.draw.rect(screen, self.color, square)


def attract(obj1, obj2):
	# Find the x, y, and z differences between the two objects
	dx = obj1.pos[0] - obj2.pos[0]
	dy = obj1.pos[1] - obj2.pos[1]
	dz = obj1.pos[2] - obj2.pos[2]

	# Distance between two objects
	r = math.sqrt(dx**2 + dy**2 + dz**2)

	# Calculate the gravitational force between them
	force = G * (obj1.mass * obj2.mass) / r**2

	# Calculate the polar angle of the force
	inclination = math.acos(dz / r)
	# Calculate the azimuthal angle of the force
	azimuthal_angle = math.atan2(dy, dx)

	# Split force vector into x, y, and z components
	# For a force with magnitude m
	# <a, b, c> = < m * sin(ɸ) * cos(θ),
	# 				m * sin(ɸ) * sin(θ),
	# 				m * cos(ɸ) >
	# where ɸ is the polar angle and θ is the azimuthal angle
	fx = force * math.sin(inclination) * math.cos(azimuthal_angle)
	fy = force * math.sin(inclination) * math.sin(azimuthal_angle)
	fz = force * math.cos(inclination)


	# Add acceleration to velocity
	obj1.velocity[0] -= (fx / obj1.mass) * dt
	obj1.velocity[1] -= (fy / obj1.mass) * dt
	obj1.velocity[2] -= (fz / obj1.mass) * dt

	obj2.velocity[0] += (fx / obj2.mass) * dt
	obj2.velocity[1] += (fy / obj2.mass) * dt
	obj2.velocity[2] += (fz / obj2.mass) * dt
