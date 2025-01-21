import pyray
from raylib import colors
from text import Text
from abstract_button import AbstractButton
from abstract_scene import AbstractScene
from block import Block
from button import *

# Класс сцены проигрыша
class GameOverScene(AbstractScene):
    def __init__(self):
        AbstractScene.__init__(self)
        
        # Добавляем текст "GAME OVER" как структуру
        self.add_structures(Block(3 * 32, 10 * 32, 608, 3 * 32))
        self.add_structures(Text("GAME OVER", position=(6 * 32, 21 * 16), size=64, color=colors.WHITE))

        # Создание кнопки "Заново"
        self.add_button(SceneButton(
            text_object=Text("Again", position=(11 * 16, 472), size=48, color=colors.WHITE),
            block_object=Block(3 * 32, 14 * 32, 288, 3 * 32, color=colors.DARKBLUE),
            scene=2
        ))

        # Создание кнопки "Меню"
        self.add_button(SceneButton(
            text_object=Text("Menu", position=(31 * 16, 472), size=48, color=colors.WHITE),
            block_object=Block(13 * 32, 14 * 32, 288, 3 * 32, color=colors.DARKBLUE),
            scene=1
        ))

    def check_buttons(self):
        # Проверка клика по кнопкам
        for button in self.buttons:
            if button.is_clicked():
                button.do()

    def draw(self):
        AbstractScene.draw(self)


# Функции для кнопок
