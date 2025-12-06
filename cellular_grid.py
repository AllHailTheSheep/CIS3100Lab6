import math

def get_xy_for_cell(u, v, R):
    """
    Converts hexagonal grid coordinates (u, v) to Cartesian (x, y).
    Center of cell (0,0) is at (0,0).
    
    Args:
        u, v (int): Hexagonal coordinates.
        R (float): Cell radius.
    Returns:
        (float, float): x, y coordinates of the BS center.
    """

    # x = sqrt(3) * R * (u + v/2)
    # y = 1.5 * R * v
    x = math.sqrt(3) * R * (u + v / 2.0)
    y = 1.5 * R * v
    return x, y

def get_distance(x1, y1, x2, y2):
    """
    Calculates Euclidean distance between two points.
    """
    return math.hypot(x2 - x1, y2 - y1)

def get_frequency_id(u, v, i, j):
    """
    Determines the frequency ID (label) for a cell at (u, v).
    Based on cluster parameters i and j.
    """
    # cluster size
    N = i * i + i * j + j * j
    
    # label assignment
    L = ((i + 1) * u + v) % N
    
    return L

def calculate_power_watts(d, gamma):
    """
    Calculates received signal power (Linear Watts).
    Assume P_tx = 1 Watt.
    Model: Pr = d^(-gamma)
    """
    if d <= 0:
        return 1.0  # Avoid division by zero
    
    return d ** (-gamma)

def calculate_CI_ratio_db(C_watts, I_watts_list):
    """
    Calculates Carrier-to-Interference ratio in dB.
    C/I = C_watts / sum(I_watts_list)
    """
    I_total = sum(I_watts_list) if I_watts_list else 0.0
    if I_total <= 0:
        return float('inf')
    ratio = C_watts / I_total
    if ratio <= 0:
        return float('-inf')
    return 10.0 * math.log10(ratio)