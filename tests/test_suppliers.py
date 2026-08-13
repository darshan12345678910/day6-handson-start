import pytest
from app.suppliers import get_supplier_for_sku


# Tests for restock_needed logic
def test_restock_needed_when_below_threshold():
    resp = get_supplier_for_sku("SKU-001", current_stock=5, threshold=10)
    assert resp["restock_needed"] is True


def test_no_restock_when_above_threshold():
    resp = get_supplier_for_sku("SKU-002", current_stock=15, threshold=10)
    assert resp["restock_needed"] is False


def test_no_restock_when_equal_threshold():
    resp = get_supplier_for_sku("SKU-003", current_stock=10, threshold=10)
    assert resp["restock_needed"] is False


def test_default_no_restock_when_values_not_provided():
    resp = get_supplier_for_sku("SKU-004")
    assert resp["restock_needed"] is False


def test_no_restock_when_only_current_stock_provided():
    resp = get_supplier_for_sku("SKU-005", current_stock=50)
    assert resp["restock_needed"] is False


def test_no_restock_when_only_threshold_provided():
    resp = get_supplier_for_sku("SKU-006", threshold=20)
    assert resp["restock_needed"] is False


def test_no_restock_when_current_stock_is_none():
    resp = get_supplier_for_sku("SKU-007", current_stock=None, threshold=10)
    assert resp["restock_needed"] is False


def test_no_restock_when_threshold_is_none():
    resp = get_supplier_for_sku("SKU-008", current_stock=5, threshold=None)
    assert resp["restock_needed"] is False


def test_restock_needed_with_zero_current_stock():
    resp = get_supplier_for_sku("SKU-009", current_stock=0, threshold=10)
    assert resp["restock_needed"] is True


def test_no_restock_with_zero_threshold():
    resp = get_supplier_for_sku("SKU-010", current_stock=0, threshold=0)
    assert resp["restock_needed"] is False


# Tests for response structure and data
def test_response_contains_all_required_fields():
    resp = get_supplier_for_sku("SKU-011")
    required_fields = [
        "supplier_id",
        "name",
        "lead_time_days",
        "min_order_qty",
        "is_active",
        "restock_needed"
    ]
    for field in required_fields:
        assert field in resp


def test_response_field_types():
    resp = get_supplier_for_sku("SKU-012")
    assert isinstance(resp["supplier_id"], str)
    assert isinstance(resp["name"], str)
    assert isinstance(resp["lead_time_days"], int)
    assert isinstance(resp["min_order_qty"], int)
    assert isinstance(resp["is_active"], bool)
    assert isinstance(resp["restock_needed"], bool)


def test_supplier_id_value():
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["supplier_id"] == "SUP-882"


def test_supplier_name_value():
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["name"] == "Global Electronics Inc."


def test_lead_time_days_value():
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["lead_time_days"] == 14


def test_min_order_qty_value():
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["min_order_qty"] == 100


def test_is_active_value():
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["is_active"] is True


def test_different_skus_return_same_supplier():
    resp1 = get_supplier_for_sku("SKU-A")
    resp2 = get_supplier_for_sku("SKU-B")
    resp3 = get_supplier_for_sku("SKU-C")
    assert resp1["supplier_id"] == resp2["supplier_id"] == resp3["supplier_id"]
    assert resp1["name"] == resp2["name"] == resp3["name"]
    assert resp1["lead_time_days"] == resp2["lead_time_days"] == resp3["lead_time_days"]


# Edge case tests
def test_large_stock_values():
    resp = get_supplier_for_sku("SKU-LARGE", current_stock=1000000, threshold=999999)
    assert resp["restock_needed"] is False


def test_negative_stock_below_positive_threshold():
    resp = get_supplier_for_sku("SKU-NEG", current_stock=-5, threshold=10)
    assert resp["restock_needed"] is True


def test_boundary_case_stock_one_below_threshold():
    resp = get_supplier_for_sku("SKU-BOUNDARY", current_stock=99, threshold=100)
    assert resp["restock_needed"] is True


@pytest.mark.parametrize(
    "current,threshold,expected",
    [
        (5.5, 6, True),
        (6.0, 6, False),
        (7.0, 6.5, False),
    ],
)
def test_float_stock_and_threshold_behavior(current, threshold, expected):
    resp = get_supplier_for_sku("SKU-FLOAT", current_stock=current, threshold=threshold)
    assert resp["restock_needed"] is expected


def test_type_error_on_incompatible_types():
    with pytest.raises(TypeError):
        get_supplier_for_sku("SKU-BAD-TYPES", current_stock="5", threshold=10)


def test_returned_dict_is_independent_between_calls():
    resp1 = get_supplier_for_sku("SKU-MUTABLE", current_stock=1, threshold=10)
    resp2 = get_supplier_for_sku("SKU-MUTABLE", current_stock=20, threshold=10)
    resp1["supplier_id"] = "MUTATED"
    assert resp2["supplier_id"] == "SUP-882"

from decimal import Decimal
import math
import pytest
from app.suppliers import get_supplier_for_sku


def test_decimal_inputs_compare_with_ints_and_decimals():
    # Decimal vs Decimal
    resp = get_supplier_for_sku("SKU-DEC-1", current_stock=Decimal("5"), threshold=Decimal("10"))
    assert resp["restock_needed"] is True

    # Decimal equal to int should not trigger restock (6 == Decimal("6"))
    resp_eq = get_supplier_for_sku("SKU-DEC-2", current_stock=Decimal("6"), threshold=6)
    assert resp_eq["restock_needed"] is False

    # Mixed types where current > threshold
    resp_gt = get_supplier_for_sku("SKU-DEC-3", current_stock=Decimal("20"), threshold=10)
    assert resp_gt["restock_needed"] is False


def test_nan_and_infinities_behavior():
    # NaN comparisons are always False -> should not trigger restock
    resp_nan = get_supplier_for_sku("SKU-NAN", current_stock=float("nan"), threshold=10)
    assert resp_nan["restock_needed"] is False

    # +inf is not less than a finite threshold -> no restock
    resp_pos_inf = get_supplier_for_sku("SKU-POS-INF", current_stock=float("inf"), threshold=10)
    assert resp_pos_inf["restock_needed"] is False

    # -inf is less than any finite threshold -> restock should be True
    resp_neg_inf = get_supplier_for_sku("SKU-NEG-INF", current_stock=float("-inf"), threshold=10)
    assert resp_neg_inf["restock_needed"] is True


def test_near_equality_float_behavior():
    # Use math.nextafter to get the largest float strictly less than 6.0 when available.
    if hasattr(math, "nextafter"):
        just_below_6 = math.nextafter(6.0, 0.0)
    else:
        # Fallback: a representable float that's just below 6.0
        just_below_6 = 5.999999999999999

    resp = get_supplier_for_sku("SKU-NEAR", current_stock=just_below_6, threshold=6.0)
    # since value is strictly less than 6.0, restock_needed should be True
    assert resp["restock_needed"] is True

    # exact 6.0 should remain False (already covered by existing tests, included here for clarity)
    resp_eq = get_supplier_for_sku("SKU-NEAR-EQ", current_stock=6.0, threshold=6.0)
    assert resp_eq["restock_needed"] is False