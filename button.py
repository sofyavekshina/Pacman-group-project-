from raylib import *
from abstract_button import AbstractButton
from block import Block
from text import Text

#def change_scene(scene):
#    print(f"переключение на сцену {scene}") #а что с реализацией сцен? - все будет

class SceneButton(AbstractButton):
    def __init__(self, text_object, block_object, scene=None):
        super().__init__(text_object=text_object, block_object=block_object, action=scene)

    def draw(self):
        if self.block_object:
            self.block_object.draw()
        if self.text_object:
            self.text_object.draw()

    def do(self):
        from game import Game
        Game().set_scene_index(self.action)

# ТАк, объясняю как с этим работать (типа документация)

# Создаем Block
#my_block = Block(100, 100, 200, 50, color=colors.GREEN)

# Создаем Text
#my_text = Text("Моя кнопка", (150, 125), size=20, color=colors.BLACK)

# Создаем кнопку, передавая Block, Text и action
#button = SceneButton(my_text, my_block, action=change_scene)

# Чтобы вызвать действие кнопки, вызываем button.do()