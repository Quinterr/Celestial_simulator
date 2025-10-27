import customtkinter as ctk


class ControlPanel:
    """Панель управления с кнопками контроля времени"""

    def __init__(self, parent):
        self.parent = parent
        self.create_widgets()

    def create_widgets(self):
        """Создает виджеты панели управления"""
        self.main_frame = ctk.CTkFrame(self.parent, width=80, fg_color="transparent")
        self.main_frame.pack(side="right", fill="y", padx=5, pady=10)

        # Кнопки управления временем
        self.t_plus_button = ctk.CTkButton(self.main_frame, text="T++", width=70)
        self.t_plus_button.pack(pady=5)

        self.play_button = ctk.CTkButton(
            self.main_frame,
            text="PLAY",
            width=70,
            fg_color="green",
            hover_color="darkgreen"
        )
        self.play_button.pack(pady=5)

        self.t_minus_button = ctk.CTkButton(self.main_frame, text="T--", width=70)
        self.t_minus_button.pack(pady=5)
