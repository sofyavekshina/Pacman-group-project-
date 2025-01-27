from exit_scene import ExitScene
from game_over_scene import GameOverScene
from game_scene import GameScene
from main_menu_scene import SceneMenu
from records_table import RecordsTable


class Game:
    __instance = None
    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self):
        if not hasattr(self, "scenes") :
            self.scenes = [
                SceneMenu(),
                GameScene(),
                GameOverScene(),
                RecordsTable(),
                ExitScene()
            ]

    def set_scene(self, scene):
        self.scene = scene
    def set_scene_index(self, new_index):
        self.set_scene(self.scenes[new_index])