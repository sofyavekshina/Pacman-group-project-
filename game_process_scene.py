import pyray
from raylib import colors
from abc import *
from abstract_scene import AbstractScene
from characters.pacman import Pacman
from characters.ghost import Inky, Blinky, Clyde, Pinky
from wall import WallMapLevel1
from counter import Counter
from seed import SeedList
from energizer import EnergizerList
import time
from block import Block

START_FEAR_TIME : time = time.time()
class GameMapLevel1():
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
        self.start_time = time.time()

    def restart(self):
        self.pacman = Pacman(9 * 32, 16 * 32, self.walls.get_list_walls())
        self.ghosts = [
            Blinky(9 * 32, 8 * 32, self.walls.get_list_walls(), self.pacman),
            Pinky(9 * 32, 10 * 32, self.walls.get_list_walls(), self.pacman),
            Inky(10 * 32, 10 * 32, self.walls.get_list_walls(), self.pacman),
            Clyde(8 * 32, 10 * 32, self.walls.get_list_walls(), self.pacman), 
            ]

    def update(self, dt):
        global START_FEAR_TIME
        '''проверка коллизий объектов'''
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
            if ghost.fear_mode and TIME_NOW - START_FEAR_TIME >= 5:
                ghost.fear_mode = 0
        
        self.pacman.update(dt)
        for ghost in self.ghosts:
            ghost.update(dt)

        #проверка жизней
        if self.health_counter.get() == 0:
            change_scene(3)

        
    def draw(self):
        self.walls.draw()
        self.pacman.draw()
        for ghost in self.ghosts:
            ghost.draw()
        self.health_counter.draw(Block(96, 832, 128, 32, colors.YELLOW), 'life', colors.BLACK)
        self.score_counter.draw(Block(96, 32, 608, 32, colors.GREEN), 'score', colors.BLACK)
        self.seeds.draw()
        self.energizers.draw()

