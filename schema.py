from enum import Enum
from pydantic import BaseModel, Field


class Intent(str, Enum):
    TRACK_ORDER = "track_order"
    CHECK_STOCK = "check_stock"
    SHIPPING = "shipping"
    RETURN = "return"
    WARRANTY = "warranty"
    OTHER = "other"


class IntentClassification(BaseModel):
    intent: Intent
    order_id: str | None = Field(default=None, description="Mã đơn hàng nếu khách cung cấp")
    phone: str | None = Field(default=None, description="Số điện thoại nếu khách cung cấp")

