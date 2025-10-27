import customtkinter as ctk
import math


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
