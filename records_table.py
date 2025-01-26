import pyray
from raylib import colors
from text import Text
from abstract_button import AbstractButton
from abstract_scene import AbstractScene
from block import Block
from button import *
from history import History


class RecordsTable(AbstractScene):
    def __init__(self, history : History):
        AbstractScene.__init__(self)
        self.history = history

        self.add_structures(Block(96, 96, 608, 96))
        self.add_structures(Text("Records:", position=(265, 115), size=64, color=colors.WHITE))
        self.add_structures(Block(96, 256, 608, 32))
        self.add_structures(Text("Score", position=(128, 260), size=25, color=colors.WHITE))
        self.add_structures(Text("Time", position=(430, 260), size=25, color=colors.WHITE))
        self.add_button(SceneButton(
            text_object=Text("Menu", position=(335, 690), size=50, color=colors.WHITE),
            block_object=Block(256, 672, 288, 80, color=colors.DARKBLUE),
            scene=1  
        ))

        '''
        scores = self.history.get_score(10)
        times = self.history.get_time(10)   
        
        for i in range(len(scores)):
            # Текст очков
            self.add_structures(Text(
                text=str(scores[i]),
                position=(80, 150 + i * 40),
                size=24,
                color=colors.WHITE
            ))

            # Текст времени
            self.add_structures(Text(
                text=f"{times[i].minute} min {times[i].second} sec",
                position=(250, 150 + i * 40),
                size=24,
                color=colors.WHITE
            ))
        '''

    def check_buttons(self):
        # Проверка кликов по кнопкам
        for button in self.buttons:
            if button.is_clicked():
                button.do()

    def draw(self):
        AbstractScene.draw(self) 
        self.history.draw(5, 96, 320)