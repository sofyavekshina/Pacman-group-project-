from abc import ABC, abstractmethod
from datetime import datetime
import pyray
from raylib import colors
import text
import block
def find_place (list : list[int | float], time_list : list, data : int | float, data_time) -> int:
    '''функция, которая находит место (индекс) новому значению в старом списке так, чтобы список оставался по убыванию'''
    if len(list) == 0 or data > list[0] or (data == list[0] and data_time <= time_list[0]): return 0
    if data <= list[-1]: return len(list)
    r : int = len(list)
    l : int = 0
    while r - l > 1:
        m : int = (r + l) // 2
        if data != list[m]:
            if data > list[m]:
                r = m
            else:
                l = m
        else:
            if data_time < time_list[m]:
                r = m
            else:
                l = m
    return r

class AbstractHistory(ABC):
    '''абстрактный класс истории'''
    def __init__ (self) -> None:
        ''' score_list - список очков, отсорченный по убыванию
            time_list - список времени, за time_list[i] секунд или минут было набрано score_list[i] очков
        '''
        self.score_list : list[any] = []
        self.time_list : list[datetime] = []

    @abstractmethod
    def add (self, data : any, data_time : datetime) -> None:
        '''Добавление данного кол-ва очков в таблицу за данное время'''
        pass

    def reset (self) -> None:
        '''очистка истории'''
        self.score_list = []
        self.time_list = []

    def get_score (self, count : int) -> list[any]:
        '''возвращает первые <count> значений из score_list'''
        return self.score_list[:count]
    
    def get_time (self, count : int) -> list[datetime]:
        '''возвращает первые <count> значений из time_list'''
        return self.time_list[:count]

    @abstractmethod
    def draw(self) -> None:
        '''отрисовка истории'''
        pass


class History(AbstractHistory):
    '''класс истории'''
    def add (self, data : int, data_time : datetime) -> None:
        '''Добавление данного кол-ва очков в таблицу за данное время'''
        index : int = find_place(self.score_list, self.time_list, data, data_time)
        self.score_list.insert(index, data)
        self.time_list.insert(index, data_time)

    def draw(self, count, start_x : int, start_y : int, color_text = colors.WHITE, color_block = colors.LIGHTGRAY, size : int = 20, font = None, length : int = 608, height : int = 32) -> None:
        '''отрисовка истории - первые count значений
        :param start_x, start_y: - координаты начала списка (верзний левый угол)
        :param color_text, color_block: - цвета текста и блока
        :param size: - размер текста
        :param font: - шрифт
        :param lenght: - длина одной строки
        :param height: - высота одной строки
        '''
        x, y = start_x, start_y
        if len(self.score_list) < count: 
            count = len(self.score_list)
        for i in range(count):
            b : block.Block = block.Block(x, y, length, height, color_block)
            t_score : text.Text = text.Text(f"{self.score_list[i]}", (x + height, y + (height - size)//2), font, color_text, size)
            t_time : text.Text = text.Text(f"{self.time_list[i].seconds // 60} min. {self.time_list[i].seconds % 60} sec.", (x + height + length // 2, y + (height - size)//2), font, color_text, size)
            b.draw()
            t_score.draw()
            t_time.draw()
            y += 2 * height
