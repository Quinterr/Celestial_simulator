import tkinter as tk

root = tk.Tk()
root.title("Celestial")
root.geometry("1920x1080")

# Создаем основной фрейм для списка (25% ширины)
left_frame = tk.Frame(root, width=480)
left_frame.pack(side=tk.LEFT, fill=tk.Y)
left_frame.pack_propagate(False)  # Фиксируем ширину фрейма

# Фрейм для кнопки добавления
button_frame = tk.Frame(left_frame)
button_frame.pack(fill=tk.X)

# Кнопка добавления нового элемента
add_button = tk.Button(button_frame, text="Add celestial", command=lambda: add_celestial())
add_button.pack(pady=5)

# Фрейм с прокруткой для списка элементов
list_frame = tk.Frame(left_frame)
list_frame.pack(fill=tk.BOTH, expand=True)

canvas = tk.Canvas(list_frame)
scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Список для хранения элементов небесных тел
celestial_items = []


def add_celestial():
    """Добавляет новый элемент в список небесных тел"""
    item_frame = tk.Frame(scrollable_frame, relief=tk.GROOVE, bd=1)
    item_frame.pack(fill=tk.X, padx=5, pady=2)

    # Поля для редактирования параметров
    tk.Label(item_frame, text="Name:").grid(row=0, column=0, sticky="w")
    name_entry = tk.Entry(item_frame)
    name_entry.insert(0, f"Celestial {len(celestial_items) + 1}")
    name_entry.grid(row=0, column=1, sticky="ew")

    tk.Label(item_frame, text="Mass:").grid(row=1, column=0, sticky="w")
    mass_entry = tk.Entry(item_frame)
    mass_entry.insert(0, "1.0")
    mass_entry.grid(row=1, column=1, sticky="ew")

    tk.Label(item_frame, text="Radius:").grid(row=2, column=0, sticky="w")
    radius_entry = tk.Entry(item_frame)
    radius_entry.insert(0, "1.0")
    radius_entry.grid(row=2, column=1, sticky="ew")

    # Кнопка удаления элемента
    remove_button = tk.Button(item_frame, text="Remove",
                              command=lambda: remove_celestial(item_frame))
    remove_button.grid(row=3, column=0, columnspan=2, pady=5)

    item_frame.columnconfigure(1, weight=1)  # Растягиваем вторую колонку
    celestial_items.append(item_frame)


def remove_celestial(item_frame):
    """Удаляет элемент из списка"""
    item_frame.destroy()
    celestial_items.remove(item_frame)


def on_closing():
    root.destroy()


root.protocol("WM_DELETE_WINDOW", on_closing)

# Добавим начальный элемент для примера
add_celestial()

root.mainloop()
