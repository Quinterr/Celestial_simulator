import customtkinter as ctk
import math

# Настройка внешнего вида
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("Celestial")
root.geometry("1920x1080")

# Главные фреймы
left_frame = ctk.CTkFrame(root, width=480, corner_radius=0)
left_frame.pack(side="left", fill="y")
left_frame.pack_propagate(False)

# Правый фрейм с полотном
right_frame = ctk.CTkFrame(root, corner_radius=0)
right_frame.pack(side="right", expand=True, fill="both")

# Фрейм для кнопок управления временем
time_buttons_frame = ctk.CTkFrame(right_frame, width=80, fg_color="transparent")
time_buttons_frame.pack(side="right", fill="y", padx=5, pady=10)

# Кнопки управления временем
t_plus_button = ctk.CTkButton(time_buttons_frame, text="T++", width=70)
t_plus_button.pack(pady=5)

play_button = ctk.CTkButton(time_buttons_frame, text="PLAY", width=70, fg_color="green", hover_color="darkgreen")
play_button.pack(pady=5)

t_minus_button = ctk.CTkButton(time_buttons_frame, text="T--", width=70)
t_minus_button.pack(pady=5)

# Создаем полотно для отрисовки
canvas_frame = ctk.CTkFrame(right_frame)
canvas_frame.pack(side="left", expand=True, fill="both", padx=10, pady=10)

canvas = ctk.CTkCanvas(canvas_frame, bg="#1e1e1e", highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Переменные для масштабирования и смещения
scale = 50.0  # пикселей на единицу
offset_x = 0
offset_y = 0
is_panning = False
last_x = 0
last_y = 0


# Функции для масштабирования и перемещения
def wheel(event):
    global scale
    scale_factor = 1.1 if event.delta > 0 else 0.9
    scale *= scale_factor
    redraw_canvas()


def start_pan(event):
    global is_panning, last_x, last_y
    is_panning = True
    last_x = event.x
    last_y = event.y


def pan(event):
    global offset_x, offset_y, last_x, last_y
    if is_panning:
        dx = event.x - last_x
        dy = event.y - last_y
        offset_x += dx / scale
        offset_y += dy / scale
        last_x = event.x
        last_y = event.y
        redraw_canvas()


def stop_pan(event):
    global is_panning
    is_panning = False


# Привязка событий мыши
canvas.bind("<MouseWheel>", wheel)
canvas.bind("<ButtonPress-1>", start_pan)
canvas.bind("<B1-Motion>", pan)
canvas.bind("<ButtonRelease-1>", stop_pan)


def redraw_canvas():
    canvas.delete("all")
    draw_grid()
    draw_celestial_bodies()


def draw_grid():
    width = canvas.winfo_width()
    height = canvas.winfo_height()

    # Вычисляем видимую область в мировых координатах
    left = -offset_x
    top = -offset_y
    right = width / scale - offset_x
    bottom = height / scale - offset_y

    # Рисуем сетку
    grid_step = get_grid_step()

    start_x = math.floor(left / grid_step) * grid_step
    start_y = math.floor(top / grid_step) * grid_step

    # Вертикальные линии
    x = start_x
    while x <= right:
        canvas_x = (x + offset_x) * scale
        canvas.create_line(canvas_x, 0, canvas_x, height, fill="#333333", width=1)
        # Подписи координат
        if abs(x) > 1e-10:  # избегаем подписи у нуля
            canvas.create_text(canvas_x + 5, 10, text=f"{x:.1f}", fill="gray", anchor="nw")
        x += grid_step

    # Горизонтальные линии
    y = start_y
    while y <= bottom:
        canvas_y = (y + offset_y) * scale
        canvas.create_line(0, canvas_y, width, canvas_y, fill="#333333", width=1)
        # Подписи координат
        if abs(y) > 1e-10:  # избегаем подписи у нуля
            canvas.create_text(10, canvas_y + 5, text=f"{y:.1f}", fill="gray", anchor="nw")
        y += grid_step

    # Оси координат
    origin_x = offset_x * scale
    origin_y = offset_y * scale
    if 0 <= origin_x <= width:
        canvas.create_line(origin_x, 0, origin_x, height, fill="#555555", width=2)
    if 0 <= origin_y <= height:
        canvas.create_line(0, origin_y, width, origin_y, fill="#555555", width=2)


def get_grid_step():
    # Автоматический выбор шага сетки в зависимости от масштаба
    ideal_step = 50.0 / scale  # хотим примерно 50 пикселей между линиями
    power = math.floor(math.log10(ideal_step))
    base_step = 10 ** power

    if ideal_step / base_step < 2:
        return base_step
    elif ideal_step / base_step < 5:
        return 2 * base_step
    else:
        return 5 * base_step


def draw_celestial_bodies():
    for item in celestial_items:
        entries = item["entries"]
        try:
            x0 = float(entries[3].get())
            y0 = float(entries[4].get())
            radius = float(entries[2].get())

            # Преобразуем координаты в координаты канваса
            canvas_x = (x0 + offset_x) * scale
            canvas_y = (y0 + offset_y) * scale
            canvas_radius = radius * scale

            # Рисуем тело
            canvas.create_oval(
                canvas_x - canvas_radius,
                canvas_y - canvas_radius,
                canvas_x + canvas_radius,
                canvas_y + canvas_radius,
                fill="lightblue",
                outline="white"
            )

            # Подпись с именем
            canvas.create_text(
                canvas_x,
                canvas_y - canvas_radius - 10,
                text=entries[0].get(),
                fill="white"
            )
        except ValueError:
            pass  # Игнорируем неверные числовые значения


# Фрейм для кнопок
button_frame = ctk.CTkFrame(left_frame, height=40, fg_color="transparent")
button_frame.pack(fill="x", pady=5)

# Кнопка добавления
add_button = ctk.CTkButton(
    button_frame,
    text="Add celestial",
    command=lambda: add_celestial()
)
add_button.pack(pady=5)

# Прокручиваемый фрейм
scrollable_frame = ctk.CTkScrollableFrame(
    left_frame,
    label_text="Celestial Bodies"
)
scrollable_frame.pack(fill="both", expand=True, padx=5, pady=5)

celestial_items = []


def add_celestial():
    """Добавляет новый элемент в список небесных тел"""
    item_frame = ctk.CTkFrame(scrollable_frame)
    item_frame.pack(fill="x", padx=5, pady=2)

    # Поля ввода
    name_label = ctk.CTkLabel(item_frame, text="Name:")
    name_label.grid(row=0, column=0, sticky="w", padx=5, pady=2)
    name_entry = ctk.CTkEntry(item_frame)
    name_entry.insert(0, f"Celestial {len(celestial_items) + 1}")
    name_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=2)

    mass_label = ctk.CTkLabel(item_frame, text="Mass:")
    mass_label.grid(row=1, column=0, sticky="w", padx=5, pady=2)
    mass_entry = ctk.CTkEntry(item_frame)
    mass_entry.insert(0, "1.0")
    mass_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=2)

    radius_label = ctk.CTkLabel(item_frame, text="Radius:")
    radius_label.grid(row=1, column=2, sticky="w", padx=5, pady=2)
    radius_entry = ctk.CTkEntry(item_frame)
    radius_entry.insert(0, "1.0")
    radius_entry.grid(row=1, column=3, sticky="ew", padx=5, pady=2)

    # Добавление полей для начальных координат
    x0_label = ctk.CTkLabel(item_frame, text="x0:")
    x0_label.grid(row=2, column=0, sticky="w", padx=5, pady=2)
    x0_entry = ctk.CTkEntry(item_frame)
    x0_entry.insert(0, "0.0")
    x0_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=2)

    y0_label = ctk.CTkLabel(item_frame, text="y0:")
    y0_label.grid(row=2, column=2, sticky="w", padx=5, pady=2)
    y0_entry = ctk.CTkEntry(item_frame)
    y0_entry.insert(0, "0.0")
    y0_entry.grid(row=2, column=3, sticky="ew", padx=5, pady=2)

    # Добавление полей для начальных скоростей
    vx0_label = ctk.CTkLabel(item_frame, text="Vx0:")
    vx0_label.grid(row=3, column=0, sticky="w", padx=5, pady=2)
    vx0_entry = ctk.CTkEntry(item_frame)
    vx0_entry.insert(0, "0.0")
    vx0_entry.grid(row=3, column=1, sticky="ew", padx=5, pady=2)

    vy0_label = ctk.CTkLabel(item_frame, text="Vy0:")
    vy0_label.grid(row=3, column=2, sticky="w", padx=5, pady=2)
    vy0_entry = ctk.CTkEntry(item_frame)
    vy0_entry.insert(0, "0.0")
    vy0_entry.grid(row=3, column=3, sticky="ew", padx=5, pady=2)

    remove_button = ctk.CTkButton(
        item_frame,
        text="Remove",
        command=lambda frame=item_frame: remove_celestial(frame),
        fg_color="red",
        hover_color="darkred"
    )
    remove_button.grid(row=4, column=0, columnspan=2, pady=5)

    item_frame.columnconfigure(1, weight=1)
    item_frame.columnconfigure(3, weight=1)

    celestial_items.append({
        "frame": item_frame,
        "entries": (name_entry, mass_entry, radius_entry, x0_entry, y0_entry, vx0_entry, vy0_entry)
    })

    # При добавлении нового тела перерисовываем канвас
    redraw_canvas()


def remove_celestial(item_frame):
    for item in celestial_items:
        if item["frame"] == item_frame:
            item["frame"].destroy()
            celestial_items.remove(item)
            break
    redraw_canvas()


# При изменении размера окна перерисовываем канвас
canvas_frame.bind("<Configure>", lambda event: redraw_canvas())

root.protocol("WM_DELETE_WINDOW", lambda: root.destroy())

# Добавляем начальный элемент
add_celestial()

root.mainloop()