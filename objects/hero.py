import config
from core.game_object import GameObject

class Hero(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, config.HERO_SIZE, config.HERO_SIZE, config.HERO_COLOR)
        self.speed = config.HERO_SPEED

    def update(self, dx, dy, walls):
        for i in range(self.speed):
            if not self.check_walls(self.x + dx, self.y, walls):
                self.x += dx
            if not self.check_walls(self.x, self.y + dy, walls):
                self.y += dy

    def check_walls(self, x, y, walls):
        for wall in walls:
            if wall.check_collision(x, y, self.width):
                return True
        return False
