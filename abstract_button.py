from abc import ABC, abstractmethod
from raylib import *

class AbstractButton(ABC):
    """
    Абстрактный класс для кнопки
    """

    def init(self, x, y, width, height, target_scene, color=None, text_object = None):
        """
            x - Координата x левого верхнего угла кнопки
            y - Координата y левого верхнего угла кнопки
            width - Ширина кнопки
            height - Высота кнопки
            target_scene - сцена, в которую нужно переместиться при нажатии
            color - Цвет кнопки
            text_object - Объект текста (ПЕРЕД СОЗДАНИЕМ КНОПКИ, СОЗДАЙТЕ ОБЪЕКТ ТЕКСТА ДЛЯ НЕЕ)
        """
        self.rect = Rectangle(x, y, width, height)
        self.target_scene = target_scene
        self.color = color
        if text_object:
            self.text_object = text_object
        else:
            self.text_object = None #По идее, эта штука спасает от ошибки

    @abstractmethod
    def draw(self):
        """
        Метод для отрисовки кнопки. Должен быть реализован в дочерних классах
        """
        pass

    def is_clicked(self):
        """
        Проверяет, была ли кнопка нажата (вернет Тру/Фолз)
        """
        mouse_position = GetMousePosition()
        return CheckCollisionPointRec(mouse_position, self.rect) and IsMouseButtonPressed(MOUSE_BUTTON_LEFT)

    def get_target_scene(self):
        """
        Возвращает имя сцены, на которую нужно переключиться при нажатии кнопки
        """
        return self.target_scene

    def get_rect(self):
        """
        Возвращает прямоугольник, описывающий кнопку
        """
        return self.rect