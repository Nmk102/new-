import contextlib

from drawzero import *

import config
from core.camera import Camera
from objects.hero import Hero
from objects.wall import Wall
from objects.spike import Spike
from objects.pickup import Pickup

hero = Hero(*config.HERO_START)
camera = Camera()

x = y = 500
color = C.red
presses = 0

pickups = [Pickup(*args) for args in config.PICKUPS]
walls = [Wall(*args) for args in config.WALLS]
spikes = [Spike(*args) for args in config.SPIKES]

while True:
    dx = 1
    dy = -1 if keyboard.pressed('up') else 1
    hero.update(dx, dy, walls)
    for spike in spikes:
        if spike.check_collision(hero.x, hero.y, hero.width) or hero.x >= config.LEVEL_END:
            hero.x, hero.y = config.HERO_START
            camera.follow = True
    if keyboard.pressed('up'):
        camera.follow = True
    camera.update(hero, keyboard.axis('a', 'd'), keyboard.axis('w', 's'))
    if keyboard.just_pressed('space'):
        presses += 1
        color = C.blue if color == C.red else C.red
        for pickup in pickups:
            pickup.color = color
    for event in events():
        if event.type == E.MOUSE_DOWN and event.button == M.LEFT:
            x, y = event.pos
    clear()
    text(C.white, 'CONTROLS / STATE', (500, 70), 48)
    text(C.white, 'Up arrow flies up; WASD moves camera', (500, 150), 32)
    text(C.white, 'Space changes color once; click places the square', (500, 205), 30)
    text(C.cyan, f'Axis: ({dx}, {dy})   Shift: {keyboard.pressed("shift")}', (500, 300), 36)
    text(C.yellow, f'Space presses: {presses}', (500, 360), 36)
    filled_circle(C.yellow, mouse.pos, 6)

    hero.draw(camera)

    for wall in walls:
        wall.draw(camera)

    for spike in spikes:
        spike.draw(camera)

    for pickup in pickups[:]:
        if pickup.check_collision(hero.x, hero.y, hero.width):
            pickups.remove(pickup)
        else:
            pickup.draw(camera)
    tick(fps=60)
