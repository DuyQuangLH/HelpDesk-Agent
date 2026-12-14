"""Phân loại ý định qua HCMUS chat completions API."""
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from schema import IntentClassification

API_URL = "https://api-fit.hcmus.edu.vn/v1/chat/completions"
MODEL = "Qwen-27B"


def classify_with_llm(question: str) -> IntentClassification:
    key = os.environ.get("HCMUS_API_KEY")
    if not key:
        raise RuntimeError("Thiếu HCMUS_API_KEY; hãy đặt biến môi trường trước khi chạy agent")
    if not key.startswith("sk-"):
        raise RuntimeError("HCMUS_API_KEY phải là key bắt đầu bằng sk-, không phải URL hoặc chuỗi Bearer.")
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": (
                "Phân loại yêu cầu khách hàng của Minh Chau Corporation. "
                "Chỉ trả JSON với đúng 3 trường: intent, order_id, phone. "
                "intent thuộc track_order, check_stock, shipping, return, warranty, other. "
                "Nếu không có mã đơn hoặc số điện thoại, đặt null. Không tự bịa thông tin."
            )},
            {"role": "user", "content": question},
        ],
        "temperature": 0,
    }
    request = Request(API_URL, data=json.dumps(payload).encode("utf-8"), method="POST",
                      headers={"Content-Type": "application/json; charset=utf-8",
                               "Authorization": f"Bearer {key}",
                               "User-Agent": "Mozilla/5.0"})
    try:
        with urlopen(request, timeout=30) as response:
            body = json.load(response)
    except HTTPError as exc:
        if exc.code == 403:
            raise RuntimeError("HCMUS API trả 403 Forbidden: kiểm tra API key, quyền dùng model Qwen-27B và endpoint; thử cùng key bằng curl để phân biệt lỗi client.") from None
        raise RuntimeError(f"HCMUS API trả HTTP {exc.code}: {exc.reason}") from None
    content = body["choices"][0]["message"]["content"].strip()
    if content.startswith("```"):
        content = content.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return IntentClassification.model_validate(json.loads(content))





