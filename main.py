from raylib import colors
import pyray
import time
"""
from game_process_scene import GameMapLevel1, GameScene
from main_menu_scene import SceneMenu
from records_table import RecordsTable
from game_over_scene import GameOverScene
from abstract_scene import AbstractScene
from history import History
"""
import function
def main() -> None:
    #change_scene(1)
    pyray.init_window(800, 896, 'Pacman')
    last_update_time = time.time()
    
    while not pyray.window_should_close():
        dt = time.time() - last_update_time
        last_update_time = time.time()
        pyray.begin_drawing()
        function.SCENE.draw()
        pyray.end_drawing()
        if function.SCENE.check(dt) == 'exit': 
            break
    pyray.close_window()
if __name__ == "__main__":
    main()