import pyray

from abstract_scene import AbstractScene


class ExitScene(AbstractScene):
    '''псевдо-сцена выхода из игры'''
    def __init__(self):
        AbstractScene.__init__(self)

    def update(self, dt):
        pyray.close_window()