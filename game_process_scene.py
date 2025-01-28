import pyray
from raylib import colors
from abc import *
from abstract_scene import AbstractScene
from characters.pacman import Pacman
from characters.ghost import Inky, Blinky, Clyde, Pinky
from wall import AbstarctWallMap, WallMapLevel1
from counter import Counter
from seed import SeedList
from energizer import EnergizerList
import time
import datetime
from block import Block
from history import History

START_FEAR_TIME : time = time.time()

class GameMap():
    '''абстракция поля'''
    def __init__(self) -> None:
        self.walls : AbstarctWallMap
        self.pacman : Pacman
        self.ghosts : list[Ghost] = []
        self.seeds : SeedList
        self.energizers : EnergizerList
        self.health_counter : Counter
        self.score_counter : Counter
        self.start_time : time
    @abstractmethod
    def restart(self) -> None:
        '''перезапуск после смерти'''
        pass
    @abstractmethod
    def update(self, dt) -> None:
        '''проверка коллизий объектов'''
        pass
    @abstractmethod
    def draw() -> None:
        '''отрисовка'''
        pass

class GameMapLevel1(GameMap):
    def __init__(self) -> None:
        self.walls = WallMapLevel1(96, 96)
        self.pacman = Pacman(9 * 32, 16 * 32, self.walls.get_list_walls())
        self.ghosts = [
            Blinky(9 * 32, 8 * 32, self.walls.get_list_walls(), self.pacman),
            Pinky(9 * 32, 10 * 32, self.walls.get_list_walls(), self.pacman),
            Inky(10 * 32, 10 * 32, self.walls.get_list_walls(), self.pacman),
            Clyde(8 * 32, 10 * 32, self.walls.get_list_walls(), self.pacman), 
            ]        
        self.seeds = SeedList(323, 'textures\seed.jpg')
        print(99)
        self.energizers = EnergizerList(4, "textures\energizer.jpg")
        self.health_counter = Counter(3)
        self.score_counter = Counter(0)

    def restart(self):
        '''перезапуск после смерти'''
        self.pacman = Pacman(9 * 32, 16 * 32, self.walls.get_list_walls())
        self.ghosts = [
            Blinky(9 * 32, 8 * 32, self.walls.get_list_walls(), self.pacman),
            Pinky(9 * 32, 10 * 32, self.walls.get_list_walls(), self.pacman),
            Inky(10 * 32, 10 * 32, self.walls.get_list_walls(), self.pacman),
            Clyde(8 * 32, 10 * 32, self.walls.get_list_walls(), self.pacman), 
            ]
        time.sleep(0.1)

    def update(self, dt) -> bool:
        '''проверка коллизий объектов
        если игра завершена - return False
        иначе - return True
        '''
        global START_FEAR_TIME
        pacman_rec = pyray.Rectangle(96 + self.pacman.x, 96 + self.pacman.y, 20, 20)

        #пакман + зерно
        for seed in self.seeds.get_seeds():
            if pyray.check_collision_recs(seed.get_rect(), pacman_rec):
                self.score_counter.add(seed.get_bonus())
                self.seeds.delete_seed(seed)

        #пакман + энержайзер
        for ener in self.energizers.get_seeds():
            if pyray.check_collision_recs(ener.get_rect(), pacman_rec):
                self.score_counter.add(ener.get_bonus())
                self.energizers.delete_seed(ener)
                for ghost in self.ghosts:
                    ghost.fear_mode = 1
                START_FEAR_TIME = time.time()
        
        #пакман + призрак (fearmode)
        cost : int = 2
        for ghost in self.ghosts:
            ghost_rec = pyray.Rectangle(96 + ghost.x, 96 + ghost.y, 20, 20)
            if pyray.check_collision_recs(ghost_rec, pacman_rec) and ghost.fear_mode:
                self.score_counter.add(cost * 100)
                cost *= cost
                ghost.x = 9 * 32
                ghost.y = 10 * 32
                ghost.fear_mode = 0
        
        #пакман + призрак (!fearmode)
        for ghost in self.ghosts:
            ghost_rec = pyray.Rectangle(96 + ghost.x, 96 + ghost.y, 20, 20)
            if pyray.check_collision_recs(ghost_rec, pacman_rec) and (not ghost.fear_mode):
                self.health_counter.add(-1)
                self.restart()

        #призрак, проверка fearmode
        TIME_NOW = time.time()
        for ghost in self.ghosts:
            if ghost.fear_mode and TIME_NOW - START_FEAR_TIME >= 10:
                ghost.fear_mode = 0
        
        self.pacman.update(dt)
        for ghost in self.ghosts:
            ghost.update(dt)

        #проверка жизней
        if self.health_counter.get() <= 0 or len(self.seeds.get_seeds()) == 0:
            return False

        return True
        
    def draw(self):
        self.walls.draw()
        self.pacman.draw()
        for ghost in self.ghosts:
            ghost.draw()
        self.seeds.draw()
        self.energizers.draw()
        self.health_counter.draw(Block(96, 832, 128, 32, colors.YELLOW), 'life', colors.BLACK)
        self.score_counter.draw(Block(96, 32, 608, 32, colors.GREEN), 'score', colors.BLACK)




class GameScene(AbstractScene):
    '''класс сцены игры'''
    def __init__(self, map : GameMap, history : History) -> None:
        AbstractScene.__init__(self)
        self.structures = [
            map,
        ]
        self.history = history
        self.start_time = time.time()
    def check(self, dt):
        '''проверка сoстояния сцены'''
        if not self.structures[0].update(dt):
            self.history.add(self.structures[0].score_counter.get(), time.time() - self.start_time)
            if self.structures[0].health_counter.get() <= 0:
                change_scene(3)
                time.sleep(0.5)
            else: 
                change_scene(1)
                time.sleep(0.5)
    """
    def draw(self, dt) -> None:
        '''отрисовка'''
        if not self.structures[0].update(dt):
            self.history.add(self.structures[2].get(), time.localtime() - self.start_time)
            if self.structures[1].get() <= 0:
                change_scene(3)
                datetime.time.sleep(1.5)
            else: 
                change_scene(1)
                datetime.time.sleep(2)
        self.structures[0].draw()
        self.structures[1].draw(Block(96, 832, 128, 32, colors.YELLOW), 'life', colors.BLACK)
        self.structures[2].draw(Block(96, 32, 608, 32, colors.GREEN), 'score', colors.BLACK)
    """
