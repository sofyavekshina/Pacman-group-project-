import pyray
from raylib import colors
from text import Text
from abstract_button import AbstractButton
from abstract_scene import AbstractScene
from block import Block


# Класс кнопки для сцены
class SceneButton(AbstractButton):
    def __init__(self, text_object, block_object, action=None):
        self.text_object = text_object
        self.block_object = block_object
        self.action = action

    def draw(self):
        # Отрисовка блока и текста кнопки
        self.block_object.draw()
        pyray.draw_text(
            self.text_object.text,
            self.text_object.position[0],
            self.text_object.position[1],
            self.text_object.size,
            self.text_object.color,
        )

    def is_clicked(self):
        # Проверка, находится ли курсор в пределах кнопки и нажата ли мышь
        mouse_x, mouse_y = pyray.get_mouse_x(), pyray.get_mouse_y()
        if (
            self.block_object.position[0] <= mouse_x <= self.block_object.position[0] + self.block_object.width
            and self.block_object.position[1] <= mouse_y <= self.block_object.position[1] + self.block_object.height
            and pyray.is_mouse_button_pressed(pyray.MOUSE_LEFT_BUTTON)
        ):
            return True
        return False

    def do(self):
        # Выполнение действия кнопки
        if self.action:
            self.action()


# Класс блока (прямоугольника)
class Block:
    def __init__(self, x, y, width, height, color=colors.GRAY):
        self.position = (x, y)
        self.width = width
        self.height = height
        self.color = color

    def draw(self):
        pyray.draw_rectangle(self.position[0], self.position[1], self.width, self.height, self.color)


# Класс сцены проигрыша
class GameOverScene(AbstractScene):
    def __init__(self, restart_action, exit_action, width=450, height=600, background_color=colors.BLACK):
        AbstractScene.__init__(self, width, height, background_color)
        
        # Добавляем текст "GAME OVER" как структуру
        self.add_structures(Text("GAME OVER", position=(110, 200), size=36, color=colors.WHITE))

        # Создание кнопки "Заново"
        self.add_button(SceneButton(
            text_object=Text("Again?", position=(90, 300), size=24, color=colors.WHITE),
            block_object=Block(80, 290, 120, 50, color=colors.DARKBLUE),
            action=restart_action
        ))

        # Создание кнопки "Меню"
        self.add_button(SceneButton(
            text_object=Text("Menu", position=(260, 300), size=24, color=colors.WHITE),
            block_object=Block(250, 290, 120, 50, color=colors.DARKBLUE),
            action=exit_action
        ))

    def check_buttons(self):
        # Проверка клика по кнопкам
        for button in self.buttons:
            if button.is_clicked():
                button.do()

    def draw(self):
        AbstractScene.draw(self)


# Функции для кнопок
def restart_game():
    print("Перезапуск!")


def exit_game():
    print("Выход из игры!")
    pyray.close_window()


# Инициализация окна
pyray.init_window(450, 600, "Game Over Scene")

# Создание сцены проигрыша
game_over_scene = GameOverScene(restart_action=restart_game, exit_action=exit_game)

# Основной цикл игры
while not pyray.window_should_close():
    pyray.begin_drawing()
    pyray.clear_background(colors.BLACK)

    # Отображение сцены проигрыша
    game_over_scene.draw()

    # Обновление событий сцены
    game_over_scene.check_buttons()

    pyray.end_drawing()

pyray.close_window()