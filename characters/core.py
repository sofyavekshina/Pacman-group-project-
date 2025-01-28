class Entity:
  
  def draw(self):
    pass

  def update(self, dt: float):
    pass

class Game:
  scene : list[Entity]

  def __init__(self):
    self.scene = []

  def set_scene(self, scene : list[Entity]):
    self.scene = scene