import customtkinter as ctk
import math


class CelestialBodyFrame:
    """Класс для представления одного небесного тела в интерфейсе"""

    def __init__(self, parent, index, on_remove_callback, on_change_callback):
        self.parent = parent
        self.index = index
        self.on_remove_callback = on_remove_callback
        self.on_change_callback = on_change_callback

        self.create_widgets()
        self.setup_bindings()

    def create_widgets(self):
        """Создает виджеты для отображения и редактирования параметров тела"""
        self.frame = ctk.CTkFrame(self.parent)
        self.frame.pack(fill="x", padx=5, pady=2)

        # Поля ввода
        self.name_entry = self.create_entry_field("Name:", 0, f"Celestial {self.index + 1}")
        self.mass_entry = self.create_entry_field("Mass:", 1, "1.0")
        self.radius_entry = self.create_entry_field("Radius:", 1, "1.0", column=2)
        self.x0_entry = self.create_entry_field("x0:", 2, "0.0")
        self.y0_entry = self.create_entry_field("y0:", 2, "0.0", column=2)
        self.vx0_entry = self.create_entry_field("Vx0:", 3, "0.0")
        self.vy0_entry = self.create_entry_field("Vy0:", 3, "0.0", column=2)

        # Кнопка удаления
        self.remove_button = ctk.CTkButton(
            self.frame,
            text="Remove",
            command=self.remove,
            fg_color="red",
            hover_color="darkred"
        )
        self.remove_button.grid(row=4, column=0, columnspan=2, pady=5)

        # Настройка весов колонок
        self.frame.columnconfigure(1, weight=1)
        self.frame.columnconfigure(3, weight=1)

    def create_entry_field(self, label_text, row, default_value, column=0):
        """Создает пару виджетов: метка и поле ввода"""
        label = ctk.CTkLabel(self.frame, text=label_text)
        label.grid(row=row, column=column, sticky="w", padx=5, pady=2)

        entry = ctk.CTkEntry(self.frame)
        entry.insert(0, default_value)
        entry.grid(row=row, column=column + 1, sticky="ew", padx=5, pady=2)

        return entry

    def setup_bindings(self):
        """Настраивает привязки событий для отслеживания изменений"""
        for entry in [self.name_entry, self.mass_entry, self.radius_entry,
                      self.x0_entry, self.y0_entry, self.vx0_entry, self.vy0_entry]:
            entry.bind("<KeyRelease>", self.on_change_callback)

    def remove(self):
        """Удаляет этот фрейм тела"""
        self.on_remove_callback(self)

    def get_data(self):
        """Возвращает данные тела в виде словаря"""
        try:
            return {
                "name": self.name_entry.get(),
                "mass": float(self.mass_entry.get()),
                "radius": float(self.radius_entry.get()),
                "x0": float(self.x0_entry.get()),
                "y0": float(self.y0_entry.get()),
                "vx0": float(self.vx0_entry.get()),
                "vy0": float(self.vy0_entry.get())
            }
        except ValueError:
            return None

    def destroy(self):
        """Уничтожает фрейм"""
        self.frame.destroy()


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


class SimulationCanvas:
    """Канвас для отображения симуляции с сеткой и небесными телами"""

    def __init__(self, parent):
        self.parent = parent
        self.scale = 50.0  # пикселей на единицу
        self.offset_x = 0
        self.offset_y = 0
        self.is_panning = False
        self.last_x = 0
        self.last_y = 0

        self.create_widgets()
        self.setup_bindings()

    def create_widgets(self):
        """Создает виджеты канваса"""
        self.canvas_frame = ctk.CTkFrame(self.parent)
        self.canvas_frame.pack(side="left", expand=True, fill="both", padx=10, pady=10)

        self.canvas = ctk.CTkCanvas(self.canvas_frame, bg="#1e1e1e", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Привязка изменения размера для перерисовки
        self.canvas_frame.bind("<Configure>", lambda event: self.redraw())

    def setup_bindings(self):
        """Настраивает привязки событий мыши"""
        self.canvas.bind("<MouseWheel>", self.on_wheel)
        self.canvas.bind("<ButtonPress-1>", self.on_button_press)
        self.canvas.bind("<B1-Motion>", self.on_pan)
        self.canvas.bind("<ButtonRelease-1>", self.on_button_release)

    def on_wheel(self, event):
        """Обработчик масштабирования колесом мыши"""
        scale_factor = 1.1 if event.delta > 0 else 0.9
        self.scale *= scale_factor
        self.redraw()

    def on_button_press(self, event):
        """Обработчик начала перемещения"""
        self.is_panning = True
        self.last_x = event.x
        self.last_y = event.y

    def on_pan(self, event):
        """Обработчик перемещения канваса"""
        if self.is_panning:
            dx = event.x - self.last_x
            dy = event.y - self.last_y
            self.offset_x += dx / self.scale
            self.offset_y += dy / self.scale
            self.last_x = event.x
            self.last_y = event.y
            self.redraw()

    def on_button_release(self, event):
        """Обработчик окончания перемещения"""
        self.is_panning = False

    def draw_grid(self):
        """Рисует координатную сетку"""
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        # Вычисляем видимую область в мировых координатах
        left = -self.offset_x
        top = -self.offset_y
        right = width / self.scale - self.offset_x
        bottom = height / self.scale - self.offset_y

        # Рисуем сетку
        grid_step = self.get_grid_step()

        start_x = math.floor(left / grid_step) * grid_step
        start_y = math.floor(top / grid_step) * grid_step

        # Вертикальные линии
        x = start_x
        while x <= right:
            canvas_x = (x + self.offset_x) * self.scale
            self.canvas.create_line(canvas_x, 0, canvas_x, height, fill="#333333", width=1)
            # Подписи координат
            if abs(x) > 1e-10:  # избегаем подписи у нуля
                self.canvas.create_text(canvas_x + 5, 10, text=f"{x:.1f}", fill="gray", anchor="nw")
            x += grid_step

        # Горизонтальные линии
        y = start_y
        while y <= bottom:
            canvas_y = (y + self.offset_y) * self.scale
            self.canvas.create_line(0, canvas_y, width, canvas_y, fill="#333333", width=1)
            # Подписи координат
            if abs(y) > 1e-10:  # избегаем подписи у нуля
                self.canvas.create_text(10, canvas_y + 5, text=f"{y:.1f}", fill="gray", anchor="nw")
            y += grid_step

        # Оси координат
        origin_x = self.offset_x * self.scale
        origin_y = self.offset_y * self.scale
        if 0 <= origin_x <= width:
            self.canvas.create_line(origin_x, 0, origin_x, height, fill="#555555", width=2)
        if 0 <= origin_y <= height:
            self.canvas.create_line(0, origin_y, width, origin_y, fill="#555555", width=2)

    def get_grid_step(self):
        """Вычисляет оптимальный шаг сетки в зависимости от масштаба"""
        ideal_step = 50.0 / self.scale  # хотим примерно 50 пикселей между линиями
        power = math.floor(math.log10(ideal_step))
        base_step = 10 ** power

        if ideal_step / base_step < 2:
            return base_step
        elif ideal_step / base_step < 5:
            return 2 * base_step
        else:
            return 5 * base_step

    def draw_celestial_bodies(self, bodies_data):
        """Рисует небесные тела на канвасе"""
        for body in bodies_data:
            try:
                x0 = body["x0"]
                y0 = body["y0"]
                radius = body["radius"]

                # Преобразуем координаты в координаты канваса
                canvas_x = (x0 + self.offset_x) * self.scale
                canvas_y = (y0 + self.offset_y) * self.scale
                canvas_radius = radius * self.scale

                # Рисуем тело
                self.canvas.create_oval(
                    canvas_x - canvas_radius,
                    canvas_y - canvas_radius,
                    canvas_x + canvas_radius,
                    canvas_y + canvas_radius,
                    fill="lightblue",
                    outline="white"
                )

                # Подпись с именем
                self.canvas.create_text(
                    canvas_x,
                    canvas_y - canvas_radius - 10,
                    text=body["name"],
                    fill="white"
                )
            except (KeyError, ValueError):
                pass  # Игнорируем неверные данные

    def redraw(self, bodies_data=None):
        """Перерисовывает канвас"""
        self.canvas.delete("all")
        self.draw_grid()
        if bodies_data:
            self.draw_celestial_bodies(bodies_data)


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
        self.control_panel = ControlPanel(right_frame)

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


# Точка входа в приложение
if __name__ == "__main__":
    app = CelestialSimulationApp()
    app.run()
