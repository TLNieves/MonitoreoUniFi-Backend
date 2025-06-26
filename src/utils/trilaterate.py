import numpy as np
import math
from itertools import combinations
from scipy.optimize import least_squares

def rssi_to_distance(rssi, tx_power=-60, n=2.0):
    """Convierte RSSI a distancia estimada con modelo logarítmico."""
    return 10 ** ((tx_power - rssi) / (10 * n))

def estan_alineados(p1, p2, p3, tolerancia=1e-5):
    """Verifica si tres puntos están alineados (área del triángulo ≈ 0)."""
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    area = abs((x1*(y2 - y3) + x2*(y3 - y1) + x3*(y1 - y2)) / 2.0)
    return area < tolerancia

def estimate_position_from_aps(aps_with_rssi, ap_height=10.0):
    """
    Estima la posición (x, y) más probable del dispositivo.
    aps_with_rssi = lista de diccionarios con 'x', 'y' y 'rssi'.
    """

    if len(aps_with_rssi) < 3:
        return None

    # Eliminar APs repetidos (mismo (x,y)) — conserva el primero
    unique = {}
    for ap in aps_with_rssi:
        key = (ap['x'], ap['y'])
        if key not in unique:
            unique[key] = ap['rssi']

    # Convertir a listas
    all_aps = [{'x': x, 'y': y, 'rssi': rssi} for (x, y), rssi in unique.items()]
    
    if len(all_aps) < 3:
        return None

    # Buscar la mejor combinación (no alineada, menor suma de distancias)
    best_comb = None
    best_sum = float('inf')

    for combo in combinations(all_aps, 3):
        p1 = (combo[0]['x'], combo[0]['y'])
        p2 = (combo[1]['x'], combo[1]['y'])
        p3 = (combo[2]['x'], combo[2]['y'])

        if estan_alineados(p1, p2, p3):
            continue

        d1 = rssi_to_distance(combo[0]['rssi'])
        d2 = rssi_to_distance(combo[1]['rssi'])
        d3 = rssi_to_distance(combo[2]['rssi'])

        if sum([d1, d2, d3]) < best_sum:
            best_comb = (combo, [d1, d2, d3])
            best_sum = sum([d1, d2, d3])

    if not best_comb:
        return None

    print ("Mejor combinación encontrada:", best_comb)
    combo, distances = best_comb
    positions = [(ap['x'], ap['y']) for ap in combo]

    # Definir función de error
    def loss(xy):
        x, y = xy
        errors = []
        for (xi, yi), di in zip(positions, distances):
            d_horizontal = math.sqrt(max(0.0, di**2 - ap_height**2))
            predicted = math.sqrt((x - xi)**2 + (y - yi)**2)
            errors.append(predicted - d_horizontal)
        return errors

    x0 = np.mean([p[0] for p in positions])
    y0 = np.mean([p[1] for p in positions])

    result = least_squares(loss, x0=[x0, y0])

    if result.success:
        x, y = result.x
        return {'x': round(x, 2), 'y': round(y, 2)}
    else:
        return None
