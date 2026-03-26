import random
import pygame

class Food:
    def __init__(self, grid_w, grid_h, snake_body):
        self.grid_w = grid_w
        self.grid_h = grid_h
        self.position = (0, 0)
        self.randomize(snake_body)

    def randomize(self, snake_body):
        available = [(x, y) for x in range(self.grid_w) for y in range(self.grid_h) if (x, y) not in snake_body]
        if not available:
            self.position = (0, 0)
        else:
            self.position = random.choice(available)

    def draw(self, surface, cell_size, color=(255, 215, 0)):
        rect = pygame.Rect(self.position[0] * cell_size, self.position[1] * cell_size, cell_size, cell_size)
        pygame.draw.rect(surface, color, rect)
