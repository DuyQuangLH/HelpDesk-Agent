"""Helpdesk Agent dùng HCMUS Qwen-27B để phân loại trước khi gọi tool."""
import json
import re
from llm import classify_with_llm
from schema import Intent
from tools import lookup_order, check_stock


def run(question: str, max_steps: int = 4, max_repeats: int = 2,
        order_tool=lookup_order, stock_tool=check_stock) -> str:
    if max_steps < 1 or max_repeats < 1:
        raise ValueError("max_steps và max_repeats phải >= 1")
    seen: dict[str, int] = {}
    for step in range(1, max_steps + 1):
        parsed = classify_with_llm(question)
        if parsed.intent == Intent.TRACK_ORDER and parsed.order_id:
            name, args, tool = "lookup_order", {"order_id": parsed.order_id}, order_tool
        elif parsed.intent == Intent.CHECK_STOCK:
            sku = re.search(r"\b[A-Z]+-\d+\b", question.upper())
            if not sku:
                return "DONE: Vui lòng cung cấp mã sản phẩm."
            name, args, tool = "check_stock", {"sku": sku.group()}, stock_tool
        elif parsed.intent == Intent.TRACK_ORDER:
            return "DONE: Vui lòng cung cấp mã đơn hàng."
        else:
            return "DONE: Vui lòng liên hệ nhân viên hỗ trợ cho yêu cầu này."
        key = name + json.dumps(args, sort_keys=True)
        seen[key] = seen.get(key, 0) + 1
        if seen[key] > max_repeats:
            return f"STOPPED: phát hiện lặp {name} x{seen[key]}; chuyển nhân viên hỗ trợ."
        try:
            observation = tool(**args)
        except (OSError, TimeoutError) as exc:
            observation = {"error": str(exc), "retryable": True}
        if not observation.get("retryable", False):
            return f"DONE sau {step} bước: {observation}"
    return f"STOPPED: hết ngân sách {max_steps} bước; chưa có câu trả lời."


