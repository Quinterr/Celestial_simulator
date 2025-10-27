from ui.celestial_list_panel import CelestialListPanel as celestial_list

def timeincr():
    bodylist = celestial_list.get_bodies_data()
    for body in bodylist:
        name = body['name']
        mass = body['mass']
        x, y = body['x0'], body['y0']
        Vx, Vy = body['vx0'], body['vy0']
        for otherbody in bodylist:
