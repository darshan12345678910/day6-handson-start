import pytest
from app.suppliers import get_supplier_for_sku


# Tests for restock_needed logic
def test_restock_needed_when_below_threshold():
    """Test restock_needed is True when current_stock < threshold"""
    resp = get_supplier_for_sku("SKU-001", current_stock=5, threshold=10)
    assert resp["restock_needed"] is True


def test_no_restock_when_above_threshold():
    """Test restock_needed is False when current_stock > threshold"""
    resp = get_supplier_for_sku("SKU-002", current_stock=15, threshold=10)
    assert resp["restock_needed"] is False


def test_no_restock_when_equal_threshold():
    """Test restock_needed is False when current_stock == threshold (strict less-than)"""
    resp = get_supplier_for_sku("SKU-003", current_stock=10, threshold=10)
    assert resp["restock_needed"] is False


def test_default_no_restock_when_values_not_provided():
    """Test restock_needed defaults to False when no parameters provided"""
    resp = get_supplier_for_sku("SKU-004")
    assert resp["restock_needed"] is False


def test_no_restock_when_only_current_stock_provided():
    """Test restock_needed is False when only current_stock is provided"""
    resp = get_supplier_for_sku("SKU-005", current_stock=50)
    assert resp["restock_needed"] is False


def test_no_restock_when_only_threshold_provided():
    """Test restock_needed is False when only threshold is provided"""
    resp = get_supplier_for_sku("SKU-006", threshold=20)
    assert resp["restock_needed"] is False


def test_no_restock_when_current_stock_is_none():
    """Test restock_needed is False when current_stock is explicitly None"""
    resp = get_supplier_for_sku("SKU-007", current_stock=None, threshold=10)
    assert resp["restock_needed"] is False


def test_no_restock_when_threshold_is_none():
    """Test restock_needed is False when threshold is explicitly None"""
    resp = get_supplier_for_sku("SKU-008", current_stock=5, threshold=None)
    assert resp["restock_needed"] is False


def test_restock_needed_with_zero_current_stock():
    """Test restock_needed is True when current_stock is 0 and threshold > 0"""
    resp = get_supplier_for_sku("SKU-009", current_stock=0, threshold=10)
    assert resp["restock_needed"] is True


def test_no_restock_with_zero_threshold():
    """Test restock_needed is False when both are 0"""
    resp = get_supplier_for_sku("SKU-010", current_stock=0, threshold=0)
    assert resp["restock_needed"] is False


# Tests for response structure and data
def test_response_contains_all_required_fields():
    """Test that response contains all documented required fields"""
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
        assert field in resp, f"Missing required field: {field}"


def test_response_field_types():
    """Test that response fields have correct data types"""
    resp = get_supplier_for_sku("SKU-012")
    
    assert isinstance(resp["supplier_id"], str), "supplier_id should be string"
    assert isinstance(resp["name"], str), "name should be string"
    assert isinstance(resp["lead_time_days"], int), "lead_time_days should be int"
    assert isinstance(resp["min_order_qty"], int), "min_order_qty should be int"
    assert isinstance(resp["is_active"], bool), "is_active should be bool"
    assert isinstance(resp["restock_needed"], bool), "restock_needed should be bool"


def test_supplier_id_value():
    """Test that supplier_id matches expected mock value"""
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["supplier_id"] == "SUP-882"


def test_supplier_name_value():
    """Test that supplier name matches expected mock value"""
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["name"] == "Global Electronics Inc."


def test_lead_time_days_value():
    """Test that lead_time_days matches expected mock value"""
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["lead_time_days"] == 14


def test_min_order_qty_value():
    """Test that min_order_qty matches expected mock value"""
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["min_order_qty"] == 100


def test_is_active_value():
    """Test that is_active matches expected mock value"""
    resp = get_supplier_for_sku("ANY-SKU")
    assert resp["is_active"] is True


def test_different_skus_return_same_supplier():
    """Test that different SKUs return the same mock supplier data"""
    resp1 = get_supplier_for_sku("SKU-A")
    resp2 = get_supplier_for_sku("SKU-B")
    resp3 = get_supplier_for_sku("SKU-C")
    
    # All should have same supplier info (excluding restock_needed which depends on params)
    assert resp1["supplier_id"] == resp2["supplier_id"] == resp3["supplier_id"]
    assert resp1["name"] == resp2["name"] == resp3["name"]
    assert resp1["lead_time_days"] == resp2["lead_time_days"] == resp3["lead_time_days"]


# Edge case tests
def test_large_stock_values():
    """Test with very large stock and threshold values"""
    resp = get_supplier_for_sku("SKU-LARGE", current_stock=1000000, threshold=999999)
    assert resp["restock_needed"] is False


def test_negative_stock_below_positive_threshold():
    """Test restock_needed with negative stock value"""
    resp = get_supplier_for_sku("SKU-NEG", current_stock=-5, threshold=10)
    assert resp["restock_needed"] is True


def test_boundary_case_stock_one_below_threshold():
    """Test restock_needed when stock is exactly 1 below threshold"""
    resp = get_supplier_for_sku("SKU-BOUNDARY", current_stock=99, threshold=100)
    assert resp["restock_needed"] is True
