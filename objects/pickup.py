import config
from core.game_object import GameObject

class Pickup(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, config.PICKUP_SIZE, config.PICKUP_SIZE, config.PICKUP_COLOR)
