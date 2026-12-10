import config
from objects.wall import Wall

class Spike(Wall):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, config.SPIKE_COLOR)
