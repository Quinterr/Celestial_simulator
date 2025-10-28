import customtkinter as ctk
import utils.calculations as calcs


class ControlPanel:
    """Панель управления с кнопками контроля времени"""

    def __init__(self, parent, celestial_panel):
        self.parent = parent
        self.celestial_panel = celestial_panel
        self.is_playing = False
        self.after_id = None
        self.create_widgets()

    def create_widgets(self):
        """Создает виджеты панели управления"""
        self.main_frame = ctk.CTkFrame(self.parent, width=80, fg_color="transparent")
        self.main_frame.pack(side="right", fill="y", padx=5, pady=10)

        # Кнопки управления временем
        self.t_plus_button = ctk.CTkButton(
            self.main_frame,
            text="T++",
            command=self.t_plus_pressed,
            width=70
        )
        self.t_plus_button.pack(pady=5)

        self.play_button = ctk.CTkButton(
            self.main_frame,
            text="PLAY",
            command=self.play_pressed,
            width=70,
            fg_color="green",
            hover_color="darkgreen"
        )
        self.play_button.pack(pady=5)

        self.t_minus_button = ctk.CTkButton(
            self.main_frame,
            text="T--",
            command=self.t_minus_pressed,
            width=70
        )
        self.t_minus_button.pack(pady=5)

    def t_plus_pressed(self):
        calcs.timeincr(0.01, celestial_panel=self.celestial_panel)

    def play_pressed(self):
        if not self.is_playing:
            # Запускаем непрерывное выполнение
            self.is_playing = True
            self.play_button.configure(
                text="PAUSE",
                fg_color="red",
                hover_color="darkred"
            )
            self._continue_play()
        else:
            # Останавливаем выполнение
            self.is_playing = False
            self.play_button.configure(
                text="PLAY",
                fg_color="green",
                hover_color="darkgreen"
            )
            if self.after_id:
                self.parent.after_cancel(self.after_id)
                self.after_id = None

    def _continue_play(self):
        """Рекурсивно вызывает timeincr с интервалом"""
        if self.is_playing:
            calcs.timeincr(0.01, celestial_panel=self.celestial_panel)
            self.after_id = self.parent.after(10, self._continue_play)  # 10ms интервал

    def t_minus_pressed(self):
        print("Кнопка T-- нажата")
