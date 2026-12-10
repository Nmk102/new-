from drawzero import *

class GameObject:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color

    def check_collision(self, x, y, size):
        return x < self.x + self.width and x + size > self.x and y < self.y + self.height and y + size > self.y

    def draw(self, camera):
        filled_rect(self.color, camera.apply(self.x, self.y), self.width, self.height)
