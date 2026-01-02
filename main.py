import object
from object import Object
import pygame, sys
from pygame.locals import *
import time


# Color values
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Initialize pygame
pygame.init()
# Create the screen
SCREENWIDTH, SCREENHEIGHT = 800, 600
DISPLAYSURF = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
# Set the screen title
pygame.display.set_caption('OrbitSim')
# Set a consistent clock
clock = pygame.time.Clock()

# Initialize planet and moon
earth = Object(0, 0, object.M, 0, 0, BLUE)
moon = Object(384400, 0, 7.348e22, 0, 1.022, WHITE)

running = True
while running:
	# Attract each planet to each other and update resulting position
	object.attract(earth, moon)
	earth.update_pos()
	moon.update_pos()

	# Fill display with black to clear screen
	DISPLAYSURF.fill(BLACK)

	# Display earth and moon
	earth.display(DISPLAYSURF, SCREENWIDTH, SCREENHEIGHT)
	moon.display(DISPLAYSURF, SCREENWIDTH, SCREENHEIGHT)


	# Debug info
	print(f"Earth: {earth.pos}")
	print(f"Moon: {moon.pos}")

	# Update the display
	pygame.display.flip()

	# Limit frame rate to 60 FPS
	clock.tick(60)

	# Event handler
	for event in pygame.event.get():
		# If close button is clicked
		if event.type == QUIT:
			running = False

pygame.quit()
sys.exit()