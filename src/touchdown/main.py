import pykraken as kn

from touchdown.scenes.scene_manager import SceneManager
from touchdown.globals import Globals

kn.init()
kn.window.create("The Herdsman", kn.Vec2(960 / 2, 864 / 2))
kn.time.set_target(60)

global_singleton = Globals()
scene_manager = SceneManager("raw/ldtk/touchdown")
scene_manager.current_scene = scene_manager.load_scene("Level_0")

while kn.window.is_open():
    kn.event.poll()
    scene_manager.current_scene.process_scene(kn.time.get_delta())

kn.quit()
