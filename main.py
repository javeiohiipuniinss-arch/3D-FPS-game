import random 
from ursina import * 
from ursina.prefabs.first_person_controller import * 
import time 
from ursina.prefabs.health_bar import HealthBar 

class Player(Entity):
    def __init__(self, **kwargs):
        super().__init__()
        self.controller = FirstPersonController(**kwargs)

        self.operator= Entity(parent=self.controller.camera_pivot, 
                        model='gun/operator.stl', 
                        scale=(0.6, 0.73, 0.7),
                        position=Vec3(0.10, -0.36, 0.06), 
                        rotation=Vec3(-90, 100, 190), 
                        texture='brick', 
                        visible=False) 

        self.thompson_gun= Entity(parent=self.controller.camera_pivot, 
                   model='gun/Gun N120313.3DS', 
                   scale=(0.06, 0.08, 0.06), 
                   position=Vec3(0.18, -0.27, 0.6), 
                   rotation=Vec3(90, 0, 90), 
                   texture='brick', 
                   visible=False)  
        self.m416= Entity(parent=self.controller.camera_pivot, 
                   model='gun/scene.gltf', 
                   scale=(0.6, 0.4, 0.5), 
                   position=Vec3(0.2, -0.18, 0.6), 
                   rotation=Vec3(0, 180, 0), 
                   texture='HK416_D', 
                   visible=False) 

        self.weapons = [self.m416, self.operator, self.thompson_gun] 

        self.current_weapon = 0 
        self.switch_weapon() 

        self.healthbar = HealthBar(100, 
        bar_color=color.red.tint(-.25),    
        roundness=0.2, 
        scale=(0.3, 0.04))

        self.start = None 
        self.speed = 60 
        self.health = 100 
        self.using_ability = False 
        self.dead = False 
        def switch_weapon(self): 

            for i, v in enumerate(self.weapons): 
                if i == self.current_weapon: 
                    v.visible = True 
            else: 
                    v.visible = False 
    def input(self, key): 
            try: 
                self.current_weapon = int(key) - 1 
                self.switch_weapon() 
            except ValueError: pass 
            if key == 'scroll up': 
                self.current_weapon = (self.current_weapon + 1) % len(self.weapons) 
                self.switch_weapon() 
            if key == 'scroll down': 
                self.current_weapon = (self.current_weapon - 1) % len(self.weapons) 
                self.switch_weapon() 
            if key == 'left mouse down' and self.current_weapon == 0: 

                bullet_position= self.weapons[self.current_weapon].position 
                bullet_rotation= self.weapons[self.current_weapon].world_rotation 
                Bullet(model='sphere', color=color.black, scale=0.2, position=bullet_position, rotation=bullet_rotation) 

def update(self): 
    if held_keys['left control']: 
        self.controller.camera_pivot.y = 10 
    else: 
        self.controller.camera_pivot.y = 20 
        self.controller.speed = 60 
        self.controller.jump_height = 20 
        self.controller.gravity = 4 

        ray = raycast(self.world_position, self.forward, distance=self.speed*time.dt) 
    if not ray.hit and time.time() - self.start < self.lifetime:self.world_position += self.forward * self.speed * time.dt 
    else: 
        destroy(self) 

class Bullet(Entity): 
    def __init__(self, lifetime=10, **kwargs): 
        super().__init__(**kwargs) 
        self.speed = player.speed 
        self.lifetime = lifetime 
        self.start = time.time() 
'''        
'''
class Enemies(Entity): 
    def __init__(self): 
        super().__init__(model='sphere', scale=(10), color=color.red, collider='box') 
        self.add_script(SmoothFollow( 
        target=player, offset=[0, 30, 0], speed=1)) 
        def create_enemies(): 
            enemies = Enemies()
            enemies.position = (random.uniform(-5, 5), 
            random.uniform(-5,5), 
            random.uniform(-5, 5)) 
            invoke(create_enemies, delay=3, repeat=True) 

app = Ursina() 
player = Player( position=(0, 100, 0), ) 


app.editor_camera = EditorCamera() 


terrain = Entity(model='plane', collider='box', scale=64, texture='grass', texture_scale=(100,100))
'''
collider='box', 
texture='grass', 
position=(0, 0, 0), 
rotation=(0, 0, 0), 
scale=(30, 0, 30)) 
'''
'''
terrain = Entity(model='platform/base/scene.gltf', 
collider='none', 
texture='brick', 
position=(0, 106, 0), 
rotation=(0, 0, 0), 
scale=(250, 100, 250)) 
'''
'''
enimies = Enemies(position=(20, 50, 20)) 

enimies2 = Enemies(position=(200, 50, 80)) 

enimies3 = Enemies(position=(-250, 50, -30)) 
'''

sky = Sky(Texture='sky') 

app.run()