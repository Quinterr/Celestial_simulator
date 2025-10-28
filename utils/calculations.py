from ui.celestial_list_panel import CelestialListPanel as celestial_list
from utils.constants import GravityCons as G
import math

def timeincr(t):
    bodylist = celestial_list.get_bodies_data()
    temp = []
    for body in bodylist:
        Fx, Fy = 0, 0
        mass = body['mass']
        x, y = body['x0'], body['y0']
        Vx, Vy = body['vx0'], body['vy0']

        for otherbody in bodylist:
            if body == otherbody:
                break

            mass1 = otherbody['mass']
            x1, y1 = otherbody['x0'], otherbody['y0']
            rho2 = (x1 - x) ** 2 + (y1 - y) ** 2
            Fg = G * (mass * mass1) / rho2
            alpha = math.atan2(y1 - y, x1 - x)
            Fx += Fg * math.cos(alpha)
            Fy += Fg * math.sin(alpha)

        ax = Fx / mass
        ay = Fy / mass

        body['x0'] = x + Vx * t + (ax * (t ** 2)) / 2
        body['y0'] = y + Vy * t + (ay * (t ** 2)) / 2
        body['vx0'] = Vx + ax * t
        body['vy0'] = Vy + ay * t
        celestial_data = [body['name'], body['radius'], body['x0'], body['y0'], body['vx0'], body['vy0']]
        temp.append(celestial_data)


    TIME += t
