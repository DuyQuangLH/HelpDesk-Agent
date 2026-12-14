"""So sánh các biến thể request HCMUS API mà không in API key."""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

URL = "https://api-fit.hcmus.edu.vn/v1/chat/completions"
key = os.environ.get("HCMUS_API_KEY")
if not key:
    raise SystemExit("Thiếu HCMUS_API_KEY")

simple = {"model": "Qwen-27B", "messages": [{"role": "user", "content": "Xin chào"}]}
variants = [
    ("minimal", simple, {}),
    ("powershell-user-agent", simple, {"User-Agent": "Mozilla/5.0"}),
    ("with-system", {"model": "Qwen-27B", "messages": [
        {"role": "system", "content": "Chỉ trả JSON."},
        {"role": "user", "content": "Xin chào"}]}, {"User-Agent": "Mozilla/5.0"}),
]
for name, payload, headers in variants:
    request = Request(URL, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), method="POST",
                      headers={"Content-Type": "application/json; charset=utf-8",
                               "Authorization": f"Bearer {key}", **headers})
    try:
        with urlopen(request, timeout=30) as response:
            print(f"{name}: HTTP {response.status}")
    except HTTPError as exc:
        print(f"{name}: HTTP {exc.code}; {exc.read(300).decode('utf-8', errors='replace')}")
    except URLError as exc:
        print(f"{name}: network error {exc.reason}")

