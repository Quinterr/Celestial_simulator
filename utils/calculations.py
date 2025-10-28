from utils.constants import GravityCons as G
from ui.celestial_list_panel import CelestialListPanel as celestial_panel
import math

def timeincr(t):
    """Обновляет позиции тел через время t"""
    bodylist = celestial_panel.get_bodies_data()
    temp = []

    for i, body in enumerate(bodylist):
        Fx, Fy = 0, 0
        mass = body['mass']
        x, y = body['x0'], body['y0']
        Vx, Vy = body['vx0'], body['vy0']

        for j, otherbody in enumerate(bodylist):
            if i == j:  # Не рассчитываем силу относительно самого себя
                continue

            mass1 = otherbody['mass']
            x1, y1 = otherbody['x0'], otherbody['y0']
            rho2 = (x1 - x) ** 2 + (y1 - y) ** 2

            # Избегаем деления на ноль
            if rho2 == 0:
                continue

            Fg = G * (mass * mass1) / rho2
            alpha = math.atan2(y1 - y, x1 - x)
            Fx += Fg * math.cos(alpha)
            Fy += Fg * math.sin(alpha)

        ax = Fx / mass if mass != 0 else 0
        ay = Fy / mass if mass != 0 else 0

        # Обновляем координаты и скорости
        new_x = x + Vx * t + (ax * (t ** 2)) / 2
        new_y = y + Vy * t + (ay * (t ** 2)) / 2
        new_vx = Vx + ax * t
        new_vy = Vy + ay * t

        # Сохраняем обновленные данные
        celestial_data = [
            body['name'],
            body['mass'],  # масса остается неизменной
            body['radius'],  # радиус остается неизменным
            new_x,
            new_y,
            new_vx,
            new_vy
        ]
        temp.append(celestial_data)

    # Устанавливаем обновленные данные обратно в панель
    celestial_panel.set_bodies_data(temp)
