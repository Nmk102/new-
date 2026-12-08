import contextlib

from drawzero import *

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
            self.x = target.x + 7 - 500
            self.y = target.y + 7 - 500

    def apply(self, x, y):
        return (x - self.x, y - self.y)

class Pickup:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def check_collision(self, x, y):
        return (self.x <= x <= self.x + 15) and (self.y <= y <= self.y + 15)

    def draw(self):
        filled_rect(color, camera.apply(self.x, self.y), 15, 15)

class Wall:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def check_collision(self, x, y, size):
        return x < self.x + self.width and x + size > self.x and y < self.y + self.height and y + size > self.y

    def draw(self):
        filled_rect(C.gray, camera.apply(self.x, self.y), self.width, self.height)

class Hero:
    def __init__(self, x, y):
        self.color = C.red
        self.speed = 10
        self.size = 35

        self.x = x
        self.y = y

    def update(self, dx, dy):
        for i in range(self.speed):
            if not self.check_walls(self.x + dx, self.y):
                self.x += dx
            if not self.check_walls(self.x, self.y + dy):
                self.y += dy

    def check_walls(self, x, y):
        for wall in walls:
            if wall.check_collision(x, y, 15):
                return True
        return False

    def draw(self):
        filled_rect(C.white, camera.apply(self.x, self.y), 15, 15)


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
    Wall(400, 400, 200, 20),
    Wall(700, 500, 20, 200),
    Wall(150, 600, 250, 20),
    Wall(1500, 300, 20, 400),
]

while True:
    dx = keyboard.axis('left', 'right')
    dy = keyboard.axis('up', 'down')
    hero.update(dx, dy)
    if dx != 0 or dy != 0:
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
    text(C.white, 'Arrows move hero; WASD moves camera', (500, 150), 32)
    text(C.white, 'Space changes color once; click places the square', (500, 205), 30)
    text(C.cyan, f'Axis: ({dx}, {dy})   Shift: {keyboard.pressed("shift")}', (500, 300), 36)
    text(C.yellow, f'Space presses: {presses}', (500, 360), 36)
    #filled_rect(color, (x, y), 35, 35)
    filled_circle(C.yellow, mouse.pos, 6)

    hero.draw()

    for wall in walls:
        wall.draw()

    for pickup in pickups[:]:
        if (pickup.check_collision(hero.x, hero.y)):
            pickups.remove(pickup)
        else:
            pickup.draw()
    tick(fps=60)
