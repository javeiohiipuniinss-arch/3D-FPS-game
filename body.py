from ursina import *
from player import Player

app = Ursina()

ground = Entity(
    model='plane',
    collider='box',
    scale=64,
    texture='grass',
    texture_scale=(100,100)
)

player = Player(
    model='cube',
    z=-10,
    color=color.orange,
    origin_y=10
)

Sky()

app.run()