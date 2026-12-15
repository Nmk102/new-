from drawzero import *

from world import World

def main():
    world = World()
    while True:
        world.update()
        world.draw()
        tick(fps=60)

main()
