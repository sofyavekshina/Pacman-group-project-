import pyray
from raylib import colors
import text
import block
class Counter:
    '''класс счетчик
    start_value - изначальньное значение
    value - текущее значение
    '''
    def __init__(self, start_value : int | float) -> None:
        self.value : int | float = start_value
        self.start_value : int | float = start_value
    
    def reset(self) -> None:
        '''сброс текущего значения до начального'''
        self.value = self.start_value
    
    def add(self, add_value : int | float) -> None:
        '''изменение текущего значения на данное число'''
        self.value += add_value

    def get(self) -> int | float: 
        return self.value
    
    def draw(self, block : block.Block = block.Block(0, 0, 608, 32, colors.GRAY), text_before : str = '', color_text = colors.WHITE, size : int = 20, font = None, ) -> None:
        '''отрисовка счета
        :param block: - рамка (прямоугольник), в котором будет сам счет
        :param text_befor: - текст перед счетом
        :param color_text: - цвета текста
        :param size: - размер текста
        :param font: - шрифт
        
        '''
        t : text.Text = text.Text(f"{text_before}: {self.value}", (block.position[0] + size // 4, block.position[1] + (block.height - size)//2), font, color_text, size)
        block.draw()
        t.draw()
