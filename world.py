from drawzero import *

import config
from core.camera import Camera
from objects.hero import Hero
from objects.wall import Wall
from objects.spike import Spike

class World:
    def __init__(self):
        self.hero = Hero(*config.HERO_START)
        self.camera = Camera()
        self.walls = [Wall(*args) for args in config.WALLS]
        self.spikes = [Spike(*args) for args in config.SPIKES]
        self.game_over = False

    def restart(self):
        self.hero.x, self.hero.y = config.HERO_START
        self.camera.follow = True
        self.game_over = False

    def update(self):
        if self.game_over:
            self.update_game_over()
        else:
            self.update_play()

    def update_play(self):
        dy = -1 if keyboard.pressed('up') else 1
        self.hero.update(1, dy, self.walls)
        if keyboard.pressed('up'):
            self.camera.follow = True
        self.camera.update(self.hero, keyboard.axis('a', 'd'), keyboard.axis('w', 's'))
        for spike in self.spikes:
            if spike.check_collision(self.hero.x, self.hero.y, self.hero.width):
                self.game_over = True
        if self.hero.x >= config.LEVEL_END:
            self.restart()

    def update_game_over(self):
        for event in events():
            if event.type == E.MOUSE_DOWN and event.button == M.LEFT:
                px, py = event.pos
                if 400 <= px <= 600 and 500 <= py <= 560:
                    self.restart()
        if keyboard.just_pressed('r'):
            self.restart()

    def draw(self):
        clear()
        if self.game_over:
            self.draw_game_over()
        else:
            self.draw_play()

    def draw_play(self):
        self.hero.draw(self.camera)
        for wall in self.walls:
            wall.draw(self.camera)
        for spike in self.spikes:
            spike.draw(self.camera)

    def draw_game_over(self):
        text(C.red, 'GAME OVER', (500, 400), 72)
        filled_rect(C.gray, (400, 500), 200, 60)
        text(C.white, 'Restart', (500, 530), 36)
