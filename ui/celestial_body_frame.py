import customtkinter as ctk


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

    def set_data(self, data):
        """Устанавливает данные тела из массива значений"""
        # Проверяем, что data - это список/кортеж с достаточным количеством элементов
        if isinstance(data, (list, tuple)) and len(data) >= 7:
            # Предполагаем порядок: [name, mass, radius, x0, y0, vx0, vy0]
            self.name_entry.delete(0, 'end')
            self.name_entry.insert(0, str(data[0]))

            self.mass_entry.delete(0, 'end')
            self.mass_entry.insert(0, str(data[1]))

            self.radius_entry.delete(0, 'end')
            self.radius_entry.insert(0, str(data[2]))

            self.x0_entry.delete(0, 'end')
            self.x0_entry.insert(0, str(data[3]))

            self.y0_entry.delete(0, 'end')
            self.y0_entry.insert(0, str(data[4]))

            self.vx0_entry.delete(0, 'end')
            self.vx0_entry.insert(0, str(data[5]))

            self.vy0_entry.delete(0, 'end')
            self.vy0_entry.insert(0, str(data[6]))

        elif isinstance(data, dict):
            # Обратная совместимость со словарем
            self.name_entry.delete(0, 'end')
            self.name_entry.insert(0, data.get('name', f'Celestial {self.index + 1}'))

            self.mass_entry.delete(0, 'end')
            self.mass_entry.insert(0, str(data.get('mass', 1.0)))

            self.radius_entry.delete(0, 'end')
            self.radius_entry.insert(0, str(data.get('radius', 1.0)))

            self.x0_entry.delete(0, 'end')
            self.x0_entry.insert(0, str(data.get('x0', 0.0)))

            self.y0_entry.delete(0, 'end')
            self.y0_entry.insert(0, str(data.get('y0', 0.0)))

            self.vx0_entry.delete(0, 'end')
            self.vx0_entry.insert(0, str(data.get('vx0', 0.0)))

            self.vy0_entry.delete(0, 'end')
            self.vy0_entry.insert(0, str(data.get('vy0', 0.0)))

    def destroy(self):
        """Уничтожает фрейм"""
        self.frame.destroy()
