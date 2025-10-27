import customtkinter as ctk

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

# Создаем полотно для отрисовки событий
canvas = ctk.CTkCanvas(right_frame, bg="#2b2b2b", highlightthickness=0)
canvas.pack(fill="both", expand=True, padx=10, pady=10)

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
    celestial_items.append({
        "frame": item_frame,
        "entries": (name_entry, mass_entry, radius_entry, x0_entry, y0_entry, vx0_entry, vy0_entry)
    })

def remove_celestial(item_frame):
    for item in celestial_items:
        if item["frame"] == item_frame:
            item["frame"].destroy()
            celestial_items.remove(item)
            break

root.protocol("WM_DELETE_WINDOW", lambda: root.destroy())

# Добавляем начальный элемент
add_celestial()

root.mainloop()