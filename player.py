import random 
from ursina import * 
from ursina.prefabs.first_person_controller import * 
import time 
from ursina.prefabs.health_bar import HealthBar 

class Player(Entity):
    def __init__(self, **kwargs):
        super().__init__()
        self.controller = FirstPersonController(**kwargs)

        self.healthbar = HealthBar(100, 
        bar_color=color.red.tint(-.25),    
        roundness=0.2, 
        scale=(0.3, 0.04))

        self.start = None 
        self.speed = 60 
        self.health = 100 
        self.using_ability = False 
        self.dead = False 

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.is_pressed = False
        self.scale = (1, 1)
        self.color = color.red
        self.collider = 'box'

    def update(self): 
        if held_keys['escape']:
            application.quit()