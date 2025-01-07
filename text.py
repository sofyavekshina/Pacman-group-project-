import pyray
from raylib import colors

class Text:
    """
        Класс текста
        
        :param text: Строка текста для отображения.
        :param position: Кортеж координат (x, y) для отображения текста.
        :param font: Шрифт для текста. Если None, используется стандартный шрифт.
        :param color: Цвет текста (по умолчанию черный).
        :param size: Размер текста (по умолчанию 20).
        """
    
    def __init__(self, text, position, font=None, color=colors.BLACK, size=20):
        self.text = text
        self.position = position
        self.font = font
        self.color = color
        self.size = size

    def draw(self):
        """
        Метод для отображения текста на экране.
        """
        if self.font:
            pyray.draw_text_ex(self.font, self.text, pyray.Vector2(*self.position), self.size, 1, self.color)
        else:
            pyray.draw_text(self.text, self.position[0], self.position[1], self.size, self.color)

    def set_text(self, new_text):
        """
        Установить новый текст.
        
        :param new_text: Новый текст для отображения.
        """
        self.text = new_text

    def get_text(self):
        """
        Получить текущий текст.
        
        :return: Текущая строка текста.
        """
        return self.text

    def set_font(self, font):
        """
        Установить новый шрифт.
        
        :param font: Шрифт для текста.
        """
        self.font = font

    def set_color(self, new_color):
        """
        Установить новый цвет текста.
        
        :param new_color: Новый цвет (например, pyray.RED).
        """
        self.color = new_color

    def set_position(self, new_position):
        """
        Установить новую позицию текста.
        
        :param new_position: Кортеж (x, y) новой позиции текста.
        """
        self.position = new_position

    def set_size(self, new_size):
        """
        Установить новый размер текста.
        
        :param new_size: Новый размер текста.
        """
        self.size = new_size