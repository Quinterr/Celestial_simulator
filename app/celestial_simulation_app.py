import customtkinter as ctk
from ui.celestial_list_panel import CelestialListPanel
from ui.simulation_canvas import SimulationCanvas
from ui.control_panel import ControlPanel


class CelestialSimulationApp:
    """Главный класс приложения для симуляции небесных тел"""

    def __init__(self):
        self.root = None
        self.celestial_panel = None
        self.simulation_canvas = None
        self.control_panel = None

        self.setup_app()

    def setup_app(self):
        """Настраивает главное окно приложения"""
        # Настройка внешнего вида
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Создание главного окна
        self.root = ctk.CTk()
        self.root.title("Celestial Simulation")
        self.root.geometry("1920x1080")

        # Создание правого фрейма для канваса и управления
        right_frame = ctk.CTkFrame(self.root, corner_radius=0)
        right_frame.pack(side="right", expand=True, fill="both")

        # Инициализация компонентов
        self.celestial_panel = CelestialListPanel(self.root, self.on_bodies_change)
        self.simulation_canvas = SimulationCanvas(right_frame)
        self.control_panel = ControlPanel(self.root, self.celestial_panel)

        # Обработка закрытия окна
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        # Добавляем начальное тело
        self.celestial_panel.add_celestial()

    def on_bodies_change(self):
        """Обработчик изменения списка тел или их параметров"""
        bodies_data = self.celestial_panel.get_bodies_data()
        self.simulation_canvas.redraw(bodies_data)

    def on_close(self):
        """Обработчик закрытия приложения"""
        self.root.destroy()

    def run(self):
        """Запускает главный цикл приложения"""
        self.root.mainloop()
