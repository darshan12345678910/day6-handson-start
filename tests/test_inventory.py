from app.warehouses import calculate_transfer_cost
from app.inventory import check_and_reorder
from unittest.mock import patch


def test_calculate_transfer_cost_short_distance():
    # base_cost = 10 * 0.50 = 5.0
    # tax = 5.0 * 0.08 = 0.4 (rounded to 2 decimals -> 0.40)
    # total = 5.0 + 0.40 = 5.40
    cost = calculate_transfer_cost(20.0, 10.0)
    assert cost == 5.40


def test_calculate_transfer_cost_long_distance():
    # base = (10 * 0.50) + (100 * 0.10) = 5.0 + 10.0 = 15.0
    # tax = 15.0 * 0.08 = 1.20
    # total = 15.0 + 1.20 = 16.20
    cost = calculate_transfer_cost(100.0, 10.0)
    assert cost == 16.20


@patch('app.inventory.dispatch_purchase_order')
def test_check_and_reorder_triggers_successfully(mock_dispatch):
    mock_dispatch.return_value = {"id": "PO-12345"}

    result = check_and_reorder("PROD-999", 5, 10)

    assert result["reorder_triggered"] is True
    assert result["po_id"] == "PO-12345"
    mock_dispatch.assert_called_once()
