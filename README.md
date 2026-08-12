# Nova Inventory Service

The Inventory Service manages stock levels, supplier reordering, and warehouse transfers for NovaABC Electronics.

## Local Setup
1. Create a virtual environment: `python -m venv venv`
2. Activate it: `source venv/bin/activate` (or `venv\Scripts\activate` on Windows)
3. Install dependencies: `pip install flask pytest`
4. Run tests: `PYTHONPATH=. pytest tests/`

## Core API Endpoints

### `POST /api/v1/reserve_inventory`
Reserves inventory for an impending customer checkout.

**Request Format:**
```json
{
  "sku": "PROD-123",
  "qty": 2
}
```

**Response Format (Success):**
```json
{
  "status": "reserved",
  "reservation_id": "RES-9999",
  "warehouse": "WH-MAIN-1"
}
```
