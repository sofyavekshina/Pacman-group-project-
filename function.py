from game_process_scene import GameMapLevel1, GameScene
from main_menu_scene import SceneMenu
from records_table import RecordsTable
from game_over_scene import GameOverScene
from exit import Exit
from abstract_scene import AbstractScene
from history import History
history = History()
map_level1 = GameMapLevel1()
SCENE_DICT : dict[int, AbstractScene] = {
        0 : Exit(),
        1 : SceneMenu(),
        2 : GameScene(map_level1, history),
        3 : GameOverScene(),
        4 : RecordsTable(history),
        }
SCENE : AbstractScene = SCENE_DICT[1]
def change_scene(scene_num : int):
    global SCENE_DICT
    global SCENE
    SCENE = SCENE_DICT[scene_num]
    map_level1 = GameMapLevel1()
    SCENE_DICT[2] = GameScene(map_level1, history)
    print(scene_num)