import config
from core.game_object import GameObject

class Wall(GameObject):
    def __init__(self, x, y, width, height, color=config.WALL_COLOR):
        super().__init__(x, y, width, height, color)
