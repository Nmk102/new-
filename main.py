import contextlib

from drawzero import *

class GameClass:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color

    def check_collision(self, x, y, size):
        return x < self.x + self.width and x + size > self.x and y < self.y + self.height and y + size > self.y

    def draw(self):
        filled_rect(self.color, camera.apply(self.x, self.y), self.width, self.height)

class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.speed = 10
        self.follow = True

    def update(self, target, dx, dy):
        if dx != 0 or dy != 0:
            self.follow = False
            self.x += dx * self.speed
            self.y += dy * self.speed
        if self.follow:
            self.x = target.x + target.width // 2 - 500
            self.y = 0

    def apply(self, x, y):
        return (x - self.x, y - self.y)

class Pickup(GameClass):
    def __init__(self, x, y):
        super().__init__(x, y, 15, 15, C.red)

    def draw(self):
        self.color = color
        super().draw()

class Wall(GameClass):
    def __init__(self, x, y, width, height, color=C.gray):
        super().__init__(x, y, width, height, color)

class Spike(Wall):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, C.red)

class Hero(GameClass):
    def __init__(self, x, y):
        super().__init__(x, y, 15, 15, C.white)
        self.speed = 5

    def update(self, dx, dy):
        for i in range(self.speed):
            if not self.check_walls(self.x + dx, self.y):
                self.x += dx
            if not self.check_walls(self.x, self.y + dy):
                self.y += dy

    def check_walls(self, x, y):
        for wall in walls:
            if wall.check_collision(x, y, self.width):
                return True
        return False


hero = Hero(500, 500)
camera = Camera()

x = y = 500
color = C.red
presses = 0

pickups = [
    Pickup(100, 200),
    Pickup(200, 300),
    Pickup(300, 400),
]

walls = [
    Wall(0, 250, 4000, 20),
    Wall(0, 750, 4000, 20),
]

spikes = [
    Spike(900, 710, 40, 40),
    Spike(1300, 270, 40, 160),
    Spike(1700, 550, 40, 200),
    Spike(2100, 270, 40, 220),
    Spike(2500, 490, 40, 40),
    Spike(2900, 550, 40, 200),
]

while True:
    dx = 1
    dy = -1 if keyboard.pressed('up') else 1
    hero.update(dx, dy)
    for spike in spikes:
        if spike.check_collision(hero.x, hero.y, 15) or hero.x >= 3500:
            hero.x, hero.y = 500, 500
            camera.follow = True
    if keyboard.pressed('up'):
        camera.follow = True
    camera.update(hero, keyboard.axis('a', 'd'), keyboard.axis('w', 's'))
    if keyboard.just_pressed('space'):
        presses += 1
        color = C.blue if color == C.red else C.red
    for event in events():
        if event.type == E.MOUSE_DOWN and event.button == M.LEFT:
            x, y = event.pos
    clear()
    text(C.white, 'CONTROLS / STATE', (500, 70), 48)
    text(C.white, 'Up arrow flies up; WASD moves camera', (500, 150), 32)
    text(C.white, 'Space changes color once; click places the square', (500, 205), 30)
    text(C.cyan, f'Axis: ({dx}, {dy})   Shift: {keyboard.pressed("shift")}', (500, 300), 36)
    text(C.yellow, f'Space presses: {presses}', (500, 360), 36)
    #filled_rect(color, (x, y), 35, 35)
    filled_circle(C.yellow, mouse.pos, 6)

    hero.draw()

    for wall in walls:
        wall.draw()

    for spike in spikes:
        spike.draw()

    for pickup in pickups[:]:
        if (pickup.check_collision(hero.x, hero.y, hero.width)):
            pickups.remove(pickup)
        else:
            pickup.draw()
    tick(fps=60)
