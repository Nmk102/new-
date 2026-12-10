from drawzero import C

HERO_START = (500, 500)
HERO_SIZE = 15
HERO_SPEED = 5
HERO_COLOR = C.white

CAMERA_SPEED = 10
SCREEN_CENTER = 500

WALL_COLOR = C.gray
SPIKE_COLOR = C.red
PICKUP_COLOR = C.red
PICKUP_SIZE = 15

LEVEL_END = 3500

WALLS = [
    (0, 250, 4000, 20),
    (0, 750, 4000, 20),
]

SPIKES = [
    (900, 710, 40, 40),
    (1300, 270, 40, 160),
    (1700, 550, 40, 200),
    (2100, 270, 40, 220),
    (2500, 490, 40, 40),
    (2900, 550, 40, 200),
]

PICKUPS = [
    (100, 200),
    (200, 300),
    (300, 400),
]
