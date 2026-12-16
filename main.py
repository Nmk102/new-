from drawzero import *
import random
from core.world import World

def main():
    world = World()
    while True:
        world.update()
        world.draw()
        tick(fps=60)

main()
