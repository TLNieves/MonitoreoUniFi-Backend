import numpy as np

# --- Modelo calibrado para RSSI → distancia en eje Y ---
def rssi_to_distance(rssi):
    a = -12.552763819095398
    b = -38.0
    return 10 ** ((b - rssi) / abs(a))

def estimate_position_from_aps(aps_with_rssi, ap_front_y=30):
    """
    Estima la posición (x, y) del dispositivo:
    - Y: estimado según el AP con mejor señal, asumiendo que todos los APs están en y = ap_front_y.
    - X: media ponderada de las coordenadas X según intensidad de señal (más fuerte → más peso).
    """
    if len(aps_with_rssi) < 1:
        return None

    # --- Estimar Y desde el AP con mejor señal --
    best_ap = max(aps_with_rssi, key=lambda ap: ap['rssi'])
    dy = rssi_to_distance(best_ap['rssi'])
    y_est = best_ap['y'] - dy  # asume que están todos en y = ap_front_y

    # --- Estimar X como media ponderada por "potencia" (inversa de dBm) ---
    # Convertimos RSSI a pesos: mayor RSSI (menos negativo) → más peso
    weights = []
    for ap in aps_with_rssi:
        # Para evitar división por cero, usamos un desplazamiento
        weight = 1 / (abs(ap['rssi']) + 1e-6)
        weights.append(weight)

    total_weight = sum(weights)
    x_est = sum(ap['x'] * w for ap, w in zip(aps_with_rssi, weights)) / total_weight
  
   # --- Limitar al área válida del galpón ---
    x_est = min(max(x_est, 0), 60)
    y_est = min(max(y_est, 0), 28)
    return {
        'x': float(round(x_est, 2)),
        'y': float(round(y_est, 2))
    }

# --- Ejemplo de prueba ---
aps_with_rssi = [
    {'x': 5, 'y': 30, 'rssi': -65},
    {'x': 11, 'y': 30, 'rssi': -38},
    {'x': 23, 'y': 30, 'rssi': -55}
]

print(estimate_position_from_aps(aps_with_rssi, ap_front_y=30))
