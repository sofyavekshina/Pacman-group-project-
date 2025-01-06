from abc import ABC, abstractmethod
import datetime
import pyray
from raylib import colors
def find_place (list : list[int | float], data : int | float) -> int:
    '''функция, которая находит место (индекс) новому значению в старом списке так, чтобы список оставался по убыванию'''
    if len(list) == 0 or data >= list[0]: return 0
    if data <= list[-1]: return len(list)
    r : int = len(list)
    l : int = 0
    while r - l > 1:
        m : int = (r + l) // 2
        if data >= list[m]:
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
        self.time_list : list[datetime.time] = []

    @abstractmethod
    def add (self, data : any, time : datetime.time) -> None:
        '''Добавление данного кол-ва очков в таблицу за данное время'''
        pass

    def reset (self) -> None:
        '''очистка истории'''
        self.score_list = []
        self.time_list = []

    def get_score (self, count : int) -> list[any]:
        '''возвращает первые <count> значений из score_list'''
        return self.score_list[:count]
    
    def get_time (self, count : int) -> list[datetime.time]:
        '''возвращает первые <count> значений из time_list'''
        return self.time_list[:count]

    @abstractmethod
    def draw(self) -> None:
        '''отрисовка истории'''
        pass


class History(AbstractHistory):
    '''класс истории'''
    def add (self, data : int, time : datetime.time) -> None:
        '''Добавление данного кол-ва очков в таблицу за данное время'''
        index : int = find_place(self.score_list, data)
        self.score_list.insert(index, data)
        self.time_list.insert(index, time)

    def draw(self) -> None:
        '''отрисовка истории'''
        pass