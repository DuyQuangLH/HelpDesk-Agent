"""Vòng lặp agent tối thiểu, theo s1_03_agent_loop và s1_04_stop_conditions.

Bộ chọn hành động là luật đơn giản để demo chạy offline, không cần API key.
"""
import json
import re
from schema import Intent, IntentClassification
from tools import lookup_order, check_stock


def classify(question: str) -> IntentClassification:
    upper = question.upper()
    order = re.search(r"\bAN\d{4}\b", upper)
    phone = re.search(r"\b0\d{9}\b", question)
    intent = (Intent.TRACK_ORDER if "đơn" in question.lower() else
              Intent.CHECK_STOCK if "kho" in question.lower() or "còn" in question.lower() else
              Intent.OTHER)
    return IntentClassification(intent=intent, order_id=order.group() if order else None,
                                phone=phone.group() if phone else None)


def run(question: str, max_steps: int = 4, max_repeats: int = 2,
        order_tool=lookup_order, stock_tool=check_stock) -> str:
    if max_steps < 1 or max_repeats < 1:
        raise ValueError("max_steps và max_repeats phải >= 1")
    parsed = classify(question)
    seen: dict[str, int] = {}
    for step in range(1, max_steps + 1):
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


