from raylib import *
from abstract_button import AbstractButton
from text import Text

class Button(AbstractButton):
    
    def __init__(self, x, y, width, height, target_scene, color=None, text="", font=None, text_size=20, text_color=rl.BLACK, text_position=(None, None)):
        super().__init__(x, y, width, height, target_scene, color, text="", font=font, text_size=text_size, text_color=text_color)
        self.text = text
        self.text_position = text_position or (int(x + width / 2), int(y + height / 2))  # Значение по умолчанию, по факту, оно кривое, проще заносить в него данные извне с помощью text_position()
        self.text_object = Text(self.text, self.text_position, font, text_color, text_size)
    
    def draw(self):
        DrawRectangleRec(self.rect, self.color or rl.GRAY)
        if self.text_object:
            self.text_object.draw()

# ТАк, объясняю как с этим работать 
# Создаете объект текста
# button = ButtonStartGame(100, 100, 200, 50, "game", text="Начать игру", text_color=colors.BLACK, font=font, text_size=20, text_position=(150, 125))
# text_position=(150, 125) - это важно, оно определяет где будет текст на кнопке, есть функционал по умолчанию, но он слегка сносит кнопку вниз
# пока что используйте метод is_clicked, как появятся сцены, перемещение будет встроено в Кнопки

# пока что нет реализации сцен, как только она появится, маякните, и кнопки смогут с ними работать        

# Примечание - Это не финальная версия классов кнопок, сейчас оно написано *ровно* на том уровне, чтобы оно могло существовать и работать, чтобы вы уже могли делать кнопки.