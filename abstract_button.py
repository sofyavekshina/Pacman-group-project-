from abc import ABC, abstractmethod
from raylib import *
from block import Block # Не уверен что эта строка нужна, но лишней не будет
from text import Text # Не уверен что эта строка нужна, но лишней не будет

class AbstractButton(ABC):
    """
    Абстрактный класс для кнопки
    """

    def __init__(self, text_object=None, block_object=None, action=None):
        """
            block_object  - Объект блока кнопки (ПЕРЕД СОЗДАНИЕМ КНОПКИ, СОЗДАЙТЕ ОБЪЕКТ БЛОКА ДЛЯ НЕЕ)
            text_object - Объект текста (ПЕРЕД СОЗДАНИЕМ КНОПКИ, СОЗДАЙТЕ ОБЪЕКТ ТЕКСТА ДЛЯ НЕЕ)
            action - Функция для выполнения при нажатии кнопки
        """
        self.block_object = block_object
        self.text_object = text_object
        self.action = action

    @abstractmethod
    def draw(self):
        """
        Метод для отрисовки кнопки. Должен быть реализован в дочерних классах
        """
        pass

    @abstractmethod
    def do(self):
        """
        Метод для выполнения действия кнопки. Должен быть реализован в дочерних классах
        """
        pass

    def is_clicked(self):
        """
        Проверяет, была ли кнопка нажата (вернет Тру/Фолз)
        """
        mouse_position = GetMousePosition()
        return CheckCollisionPointRec(mouse_position,
        Rectangle(self.block_object.position[0], self.block_object.position[1],
        self.block_object.width,
        self.block_object.height)) and IsMouseButtonPressed(MOUSE_BUTTON_LEFT)

    def get_block(self):
        """
        Возвращает блок, описывающий кнопку
        """
        return self.block_object

    def get_text(self):
        """
        Возвращает текст объекта
        """
        return self.text_object.text
