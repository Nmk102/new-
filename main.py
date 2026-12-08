import contextlib

from drawzero import *

class Pickup:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def check_collision(self, x, y):
        return (self.x <= x <= self.x + 15) and (self.y <= y <= self.y + 15)

    def draw(self):
        filled_rect(color, (self.x, self.y), 15, 15)

class Wall:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def check_collision(self, x, y, size):
        return x < self.x + self.width and x + size > self.x and y < self.y + self.height and y + size > self.y

    def draw(self):
        filled_rect(C.gray, (self.x, self.y), self.width, self.height)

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
        filled_rect(C.white, (self.x, self.y), 15, 15)


hero = Hero(500, 500)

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
]

while True:
    dx = keyboard.axis(('left', 'a'), ('right', 'd'))
    dy = keyboard.axis(('up', 'w'), ('down', 's'))
    hero.update(dx, dy)
    if keyboard.just_pressed('space'):
        presses += 1
        color = C.blue if color == C.red else C.red
    for event in events():
        if event.type == E.MOUSE_DOWN and event.button == M.LEFT:
            x, y = event.pos
    clear()
    text(C.white, 'CONTROLS / STATE', (500, 70), 48)
    text(C.white, 'Arrows or WASD move; Shift speeds up', (500, 150), 32)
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
