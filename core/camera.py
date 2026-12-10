import config

class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.speed = config.CAMERA_SPEED
        self.follow = True

    def update(self, target, dx, dy):
        if dx != 0 or dy != 0:
            self.follow = False
            self.x += dx * self.speed
            self.y += dy * self.speed
        if self.follow:
            self.x = target.x + target.width // 2 - config.SCREEN_CENTER
            self.y = 0

    def apply(self, x, y):
        return (x - self.x, y - self.y)
