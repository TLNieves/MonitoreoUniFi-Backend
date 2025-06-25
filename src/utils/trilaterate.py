import math

def rssi_to_distance(rssi, tx_power=-36.26, n=1.72):
    """
    Convierte un valor RSSI a distancia estimada en metros.
    """
    return 10 ** ((tx_power - rssi) / (10 * n))


def estan_alineados(p1, p2, p3, tolerancia=1e-5):
    """
    Verifica si tres puntos están alineados (área del triángulo ≈ 0).
    """
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    area = abs((x1*(y2 - y3) + x2*(y3 - y1) + x3*(y1 - y2)) / 2.0)
    return area < tolerancia


def trilaterate(p1, d1, p2, d2, p3, d3, ap_height=10.0):
    """
    Estima la posición (x, y) del handheld considerando que los AP están elevados (z = ap_height).
    """

    # Verificar que los puntos no sean iguales ni estén alineados
    if len({p1, p2, p3}) < 3 or estan_alineados(p1, p2, p3):
        return None

    # Calcular distancia horizontal en 2D, considerando la altura de los AP
    def horizontal_distance(d):
        return math.sqrt(max(0.0, d**2 - ap_height**2))

    r1 = horizontal_distance(d1)
    r2 = horizontal_distance(d2)
    r3 = horizontal_distance(d3)

    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3

    A = 2 * (x2 - x1)
    B = 2 * (y2 - y1)
    C = r1**2 - r2**2 - x1**2 + x2**2 - y1**2 + y2**2

    D = 2 * (x3 - x2)
    E = 2 * (y3 - y2)
    F = r2**2 - r3**2 - x2**2 + x3**2 - y2**2 + y3**2

    denominator = A * E - B * D
    if abs(denominator) < 1e-8:
        return None  # Sistema no resoluble

    x = (C * E - F * B) / denominator
    y = (A * F - D * C) / denominator

    return (x, y)
