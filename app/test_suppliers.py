from app.suppliers import get_supplier_for_sku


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
