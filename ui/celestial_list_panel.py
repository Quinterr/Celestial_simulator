import customtkinter as ctk
from ui.celestial_body_frame import CelestialBodyFrame


class CelestialListPanel:
    """Панель со списком небесных тел и управлением"""

    def __init__(self, parent, on_bodies_change_callback):
        self.parent = parent
        self.on_bodies_change_callback = on_bodies_change_callback
        self.celestial_bodies = []

        self.create_widgets()

    def create_widgets(self):
        """Создает виджеты панели"""
        # Основной фрейм
        self.main_frame = ctk.CTkFrame(self.parent, width=480, corner_radius=0)
        self.main_frame.pack(side="left", fill="y")
        self.main_frame.pack_propagate(False)

        # Фрейм для кнопок
        self.button_frame = ctk.CTkFrame(self.main_frame, height=40, fg_color="transparent")
        self.button_frame.pack(fill="x", pady=5)

        # Кнопка добавления
        self.add_button = ctk.CTkButton(
            self.button_frame,
            text="Add celestial",
            command=self.add_celestial
        )
        self.add_button.pack(pady=5)

        # Прокручиваемый фрейм для списка тел
        self.scrollable_frame = ctk.CTkScrollableFrame(
            self.main_frame,
            label_text="Celestial Bodies"
        )
        self.scrollable_frame.pack(fill="both", expand=True, padx=5, pady=5)

    def add_celestial(self):
        """Добавляет новое небесное тело в список"""
        body_frame = CelestialBodyFrame(
            self.scrollable_frame,
            len(self.celestial_bodies),
            self.remove_celestial,
            self.on_bodies_change
        )
        self.celestial_bodies.append(body_frame)
        self.on_bodies_change()

    def remove_celestial(self, body_frame):
        """Удаляет небесное тело из списка"""
        body_frame.destroy()
        self.celestial_bodies.remove(body_frame)
        self.on_bodies_change()

    def on_bodies_change(self, event=None):
        """Обработчик изменения параметров тел"""
        self.on_bodies_change_callback()

    def get_bodies_data(self):
        """Возвращает данные всех тел"""
        bodies_data = []
        for body in self.celestial_bodies:
            data = body.get_data()
            if data is not None:
                bodies_data.append(data)
        return bodies_data

    def set_bodies_data(self, bodies_data):
        """Устанавливает данные для всех небесных тел"""
        # Удаляем все текущие тела
        for body_frame in self.celestial_bodies[:]:  # Используем копию списка для безопасного удаления
            body_frame.destroy()
        self.celestial_bodies.clear()

        # Создаем новые тела с переданными данными
        for i, body_data in enumerate(bodies_data):
            body_frame = CelestialBodyFrame(
                self.scrollable_frame,
                i,
                self.remove_celestial,
                self.on_bodies_change
            )

            # Устанавливаем данные для каждого тела
            body_frame.set_data(body_data)

            self.celestial_bodies.append(body_frame)

        # Уведомляем об изменении
        self.on_bodies_change()
