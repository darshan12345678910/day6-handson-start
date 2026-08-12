class WarehouseDBClient:
    """Legacy database client for warehouse stock operations."""
    
    def __init__(self):
        self.connected = True
        self.mock_data = {
            "PROD-100": 150,
            "PROD-200": 5
        }

    def get_stock(self, product_id: str) -> int:
        return self.mock_data.get(product_id, 0)

    def update_stock(self, product_id: str, quantity_change: int) -> bool:
                """Update the in-memory stock level for `product_id` by `quantity_change`.

                Behavior (exact):
                - Calls `self.get_stock(product_id)` to obtain the current stock (defaults to 0
                    when the product_id is not present in `mock_data`).
                - Computes `new = current + quantity_change`.
                - If `new < 0`, the function returns False and does not modify `mock_data`.
                - Otherwise, sets `self.mock_data[product_id] = new` (creating the key if
                    it did not exist) and returns True.

                Notes:
                - There is no persistence beyond the `mock_data` dictionary.
                - The method does not validate types beyond relying on Python's arithmetic
                    behavior; invalid types will raise exceptions from the arithmetic operation.
                - The `connected` attribute is not checked or used by this method.
                """

                current = self.get_stock(product_id)
                if current + quantity_change < 0:
                        return False

                self.mock_data[product_id] = current + quantity_change
                return True
