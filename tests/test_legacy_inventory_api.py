import pytest
from unittest.mock import patch
from legacy.legacy_inventory_api import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@patch('legacy.legacy_inventory_api.WarehouseDBClient')
def test_reserve_success(mock_db_class, client):
    mock_db = mock_db_class.return_value
    mock_db.get_stock.return_value = 100
    mock_db.update_stock.return_value = True

    response = client.post('/api/v1/reserve_inventory', json={'sku': 'PROD-100', 'qty': 2})

    assert response.status_code == 200
    assert response.json['status'] == 'reserved'
    assert response.json['reservation_id'] == 'RES-9999'


@patch('legacy.legacy_inventory_api.WarehouseDBClient')
def test_reserve_insufficient_stock(mock_db_class, client):
    mock_db = mock_db_class.return_value
    mock_db.get_stock.return_value = 5

    response = client.post('/api/v1/reserve_inventory', json={'sku': 'PROD-100', 'qty': 10})

    assert response.status_code == 400
    assert response.json['error'] == 'Insufficient stock for request'


def test_reserve_missing_fields(client):
    response = client.post('/api/v1/reserve_inventory', json={'sku': 'PROD-100'})
    assert response.status_code == 400
