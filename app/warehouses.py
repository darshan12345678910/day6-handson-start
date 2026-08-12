def calculate_transfer_cost(distance_km: float, weight_kg: float) -> float:
    """
    Calculates the cost to transfer inventory between warehouses.
    Base rate is $0.50 per kg.
    If distance is over 50km, add a fuel surcharge of $0.10 per km.
    Applies standard 8% logistics tax.
    """
    base_cost = weight_kg * 0.50

    if distance_km > 50.0:
        base_cost += (distance_km * 0.10)

    tax = round(base_cost * 0.08, 2)
    total = base_cost + tax

    return round(total, 2)
