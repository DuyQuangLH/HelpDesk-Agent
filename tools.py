import json
from pathlib import Path

DATA = Path(__file__).parent / "data"


def _read(name: str) -> dict:
    return json.loads((DATA / name).read_text(encoding="utf-8-sig"))


def lookup_order(order_id: str) -> dict:
    """Tra một đơn hàng trong dữ liệu giả."""
    item = _read("orders.json").get(order_id.upper())
    return {"order_id": order_id.upper(), **item} if item else {"error": "Không tìm thấy đơn hàng"}


def check_stock(sku: str) -> dict:
    """Tra tồn kho một SKU trong dữ liệu giả."""
    item = _read("inventory.json").get(sku.upper())
    return {"sku": sku.upper(), **item} if item else {"error": "Không tìm thấy sản phẩm"}

