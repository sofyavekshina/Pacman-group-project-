import time

from .character import Character, CHARACTER_SPEED
#from .field import Field, OFFSET
import pyray
CELL_SIZE = 32
PACMAN_SIZE = 22
OFFSET = CELL_SIZE * 3
class Pacman(Character):
  def __init__(self, x: float, y: float, field: list[list[str]], health, damage_cooldown):
      super().__init__(x, y, field)
      self.health = health
      self.damage_cooldown = damage_cooldown
      self.last_damage_time = time.time()

  def draw(self):
    '''Отрисовка пакмана'''
    pyray.draw_circle(int(OFFSET + self.x + PACMAN_SIZE // 2), int(OFFSET + self.y + PACMAN_SIZE // 2), PACMAN_SIZE // 2, (255, 195, 18, 255))

  def update(self, dt : float):
    '''Обновление позиции пакмана'''
    if pyray.is_key_pressed(pyray.KeyboardKey.KEY_W):
      self.direction_x = 0
      self.direction_y = -1
    if pyray.is_key_pressed(pyray.KeyboardKey.KEY_A):
      self.direction_x = -1
      self.direction_y = 0
    if pyray.is_key_pressed(pyray.KeyboardKey.KEY_S):
      self.direction_x = 0
      self.direction_y = 1
    if pyray.is_key_pressed(pyray.KeyboardKey.KEY_D):
      self.direction_x = 1
      self.direction_y = 0

    if self.character_can_move(dt, self.direction_x, self.direction_y, PACMAN_SIZE):
      self.x += dt * self.direction_x * CHARACTER_SPEED
      self.y += dt * self.direction_y * CHARACTER_SPEED

  def damage(self):
    from game import Game
    if time.time() - self.last_damage_time > self.damage_cooldown:
      self.last_damage_time = time.time()
      self.health -= 1
      Game().scene.health_counter.add(-1)
      if self.health <= 0:
        Game().set_scene_index(2)