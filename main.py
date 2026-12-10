from drawzero import *

import config
from core.camera import Camera
from objects.hero import Hero
from objects.wall import Wall
from objects.spike import Spike

hero = Hero(*config.HERO_START)
camera = Camera()
walls = [Wall(*args) for args in config.WALLS]
spikes = [Spike(*args) for args in config.SPIKES]
game_over = False

def restart():
    global game_over
    hero.x, hero.y = config.HERO_START
    camera.follow = True
    game_over = False

while True:
    if game_over:
        for event in events():
            if event.type == E.MOUSE_DOWN and event.button == M.LEFT:
                px, py = event.pos
                if 400 <= px <= 600 and 500 <= py <= 560:
                    restart()
        if keyboard.just_pressed('r'):
            restart()
        clear()
        text(C.red, 'GAME OVER', (500, 400), 72)
        filled_rect(C.gray, (400, 500), 200, 60)
        text(C.white, 'Restart', (500, 530), 36)
        tick(fps=60)
        continue

    dy = -1 if keyboard.pressed('up') else 1
    hero.update(1, dy, walls)
    if keyboard.pressed('up'):
        camera.follow = True
    camera.update(hero, keyboard.axis('a', 'd'), keyboard.axis('w', 's'))
    for spike in spikes:
        if spike.check_collision(hero.x, hero.y, hero.width):
            game_over = True
    if hero.x >= config.LEVEL_END:
        restart()
    clear()
    hero.draw(camera)
    for wall in walls:
        wall.draw(camera)
    for spike in spikes:
        spike.draw(camera)
    tick(fps=60)
