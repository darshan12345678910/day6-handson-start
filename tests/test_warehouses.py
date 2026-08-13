# python
import math
import pytest
from app.warehouses import calculate_transfer_cost


def _expected_total(distance_km: float, weight_kg: float) -> float:
    base_cost = weight_kg * 0.50
    if distance_km > 50.0:
        base_cost += (distance_km * 0.10)
    tax = round(base_cost * 0.08, 2)
    total = base_cost + tax
    return round(total, 2)


def test_base_rate_no_surcharge():
    distance = 10.0
    weight = 10.0
    expected = _expected_total(distance, weight)  # 5.0 base, 0.40 tax -> 5.40
    assert calculate_transfer_cost(distance, weight) == expected


def test_surcharge_applies_over_50():
    distance = 100.0
    weight = 10.0
    expected = _expected_total(distance, weight)  # base 5.0 + 10.0 surcharge = 15.0; tax 1.20 -> 16.20
    assert calculate_transfer_cost(distance, weight) == expected


def test_boundary_distance_50_no_surcharge():
    distance = 50.0
    weight = 20.0
    expected = _expected_total(distance, weight)  # base 10.0, tax 0.80 -> 10.80
    assert calculate_transfer_cost(distance, weight) == expected


def test_just_over_50_triggers_surcharge_and_rounding():
    distance = 50.0001
    weight = 2.0
    expected = _expected_total(distance, weight)
    # small floating differences possible; compare with a tight approx
    assert calculate_transfer_cost(distance, weight) == pytest.approx(expected, rel=1e-9)


def test_zero_weight_with_large_distance_uses_surcharge_only():
    distance = 120.0
    weight = 0.0
    expected = _expected_total(distance, weight)  # base 0 + surcharge 12.0 => tax 0.96 -> 12.96
    assert calculate_transfer_cost(distance, weight) == expected


def test_tax_rounding_edge_case():
    # weight chosen so base_cost produces a tax that rounds up when rounded to 2 decimals
    weight = 2.47  # base = 1.235 -> tax = 0.0988 => rounded tax 0.10 -> total 1.335 -> final round 1.33 per Python rounding
    distance = 0.0
    expected = _expected_total(distance, weight)
    assert calculate_transfer_cost(distance, weight) == expected


def test_negative_distance_is_treated_as_no_surcharge():
    distance = -10.0
    weight = 10.0
    expected = _expected_total(distance, weight)  # negative distance should not add surcharge
    assert calculate_transfer_cost(distance, weight) == expected