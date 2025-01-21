from abstract_map import AbstractMap


class MapLevel1(AbstractMap):
    def draw(self):
        self.points_counter.draw()

    def start_game(self):
        self.time = 0
        self.points_counter.reset()

    def end_game(self):
        ...
