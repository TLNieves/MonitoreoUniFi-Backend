def rssi_to_distance(rssi, tx_power=-45, n=3.0):
    """
    Convierte una señal RSSI a distancia en metros usando el modelo de pérdida de trayectoria logarítmica.
    
    :param rssi: Potencia recibida (negativa, en dBm)
    :param tx_power: Potencia transmitida esperada a 1 metro (por defecto: -45 dBm)
    :param n: Exponente de pérdida de propagación (entre 2.0 y 4.0, dependiendo del entorno)
    :return: Distancia estimada en metros
    """
    return 10 ** ((tx_power - rssi) / (10 * n))

def trilaterate(p1, d1, p2, d2, p3, d3):
    """
    Calcula la posición (x, y) aproximada de un punto mediante trilateración 2D.
    
    :param p1, p2, p3: Tuplas con coordenadas (x, y) de tres access points
    :param d1, d2, d3: Distancias estimadas desde el punto a cada access point
    :return: Tupla (x, y) con la posición estimada, o None si el sistema no se puede resolver
    """
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3

    A = 2 * (x2 - x1)
    B = 2 * (y2 - y1)
    C = d1**2 - d2**2 - x1**2 + x2**2 - y1**2 + y2**2

    D = 2 * (x3 - x2)
    E = 2 * (y3 - y2)
    F = d2**2 - d3**2 - x2**2 + x3**2 - y2**2 + y3**2

    denominator = (A * E - B * D)
    if denominator == 0:
        return None  # No se puede resolver (los puntos están alineados, por ejemplo)

    x = (C * E - F * B) / denominator
    y = (A * F - D * C) / denominator

    return (x, y)