from typing import Dict, Any
from app.suppliers import get_supplier_for_sku
from app.warehouses import calculate_transfer_cost


def dispatch_purchase_order(supplier_id: str, product_id: str, quantity: int) -> Dict[str, Any]:
    """
    Dispatches a purchase order to the given supplier.
    Returns the created PO record. This is a local stub; a real integration
    would call the supplier's ordering API.
    """
    po_id = f"PO-{supplier_id}-{product_id}-{quantity}"
    return {
        "id": po_id,
        "supplier_id": supplier_id,
        "product_id": product_id,
        "quantity": quantity,
        "status": "submitted",
    }


def check_and_reorder(product_id: str, current_stock: int, threshold: int) -> Dict[str, Any]:
    """
    Checks if stock is below the safety threshold and triggers a supplier reorder.
    Ensures minimum order quantities are respected.
    """
    if current_stock > threshold:
        return {"status": "ok", "reorder_triggered": False}

    supplier = get_supplier_for_sku(product_id, current_stock=current_stock, threshold=threshold)

    if not supplier.get("is_active"):
        raise ValueError(f"Supplier {supplier.get('supplier_id')} is currently inactive.")

    min_qty = supplier.get("min_order_qty", 50)
    deficit = threshold - current_stock + 20
    order_qty = max(min_qty, deficit)

    po_response = dispatch_purchase_order(supplier["supplier_id"], product_id, order_qty)

    return {
        "status": "reordered",
        "reorder_triggered": True,
        "po_id": po_response.get("id", "UNKNOWN"),
        "qty": order_qty
    }
