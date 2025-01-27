import pyray
from raylib import colors
import text
import block
class Counter:
    '''класс счетчик
    start_value - изначальньное значение
    value - текущее значение
    label - текст
    '''
    def __init__(self, start_value : int | float, label: str, block: block.Block) -> None:
        self.value : int | float = start_value
        self.start_value : int | float = start_value
        self.label = label
        self.block = block

    def reset(self) -> None:
        '''сброс текущего значения до начального'''
        self.value = self.start_value
    
    def add(self, add_value : int | float) -> None:
        '''изменение текущего значения на данное число'''
        self.value += add_value

    def get(self) -> int | float: 
        return self.value
    
    def draw(self, color_text = colors.WHITE, size : int = 20, font = None, ) -> None:
        '''отрисовка счета
        :param block: - рамка (прямоугольник), в котором будет сам счет
        :param text_befor: - текст перед счетом
        :param color_text: - цвета текста
        :param size: - размер текста
        :param font: - шрифт
        
        '''
        t: text.Text = text.Text(f"{self.label}: {self.value}", (
        self.block.position[0] + size // 4, self.block.position[1] + (self.block.height - size) // 2), font, color_text,
                                 size)
        self.block.draw()
        t.draw()
