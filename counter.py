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
    
    def draw(self, start_x : int, start_y : int, text_before : str = '', color_text = colors.WHITE, color_block = colors.GRAY, size : int = 20, font = None, length : int = 608, height : int = 32) -> None:
        '''отрисовка счета
        :param start_x, start_y: - координаты начала блока со счетом (верхний левый угол)
        :param text_befor: - текст перед счетом
        :param color_text, color_block: - цвета текста и блока
        :param size: - размер текста
        :param font: - шрифт
        :param length: - длина одной строки
        :param height: - высота одной строки
        
        '''
        b : block.Block = block.Block(start_x, start_y, length, height, color_block)
        t : text.Text = text.Text(f"{text_before}: {self.value}", (start_x + 5, start_y + (height - size)//2), font, color_text, size)
        b.draw()
        t.draw()
