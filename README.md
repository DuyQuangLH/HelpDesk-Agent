# HelpDesk Agent · Buổi 1

Doanh nghiệp: **Minh Chau Technologies Corporation** (MCT Corp.), doanh nghiệp chuyên cung cấp và phân phối các thiết bị, giải pháp công nghệ và hệ thống trang thiết bị văn phòng.

Năm loại yêu cầu khách thường gửi:

1. Tra trạng thái đơn hàng.
2. Kiểm tra tồn kho sản phẩm.
3. Hỏi thời gian giao hàng.
4. Yêu cầu đổi hoặc trả hàng.
5. Hỏi thông tin bảo hành.

## Cài đặt và chạy

Cần Python 3.10+ và API key cho HCMUS Qwen-27B. Cài dependency:

```powershell
python -m pip install -r requirements.txt
$env:HCMUS_API_KEY = "<API key>"
python demo.py
```

Agent gửi câu hỏi tới `https://api-fit.hcmus.edu.vn/v1/chat/completions` để phân loại ý định bằng model `Qwen-27B` và kiểm tra JSON trả về bằng schema Pydantic. Sau đó agent gọi tool tra đơn hàng hoặc tồn kho trên dữ liệu JSON giả. Key chỉ được đọc từ biến môi trường, không lưu trong repo. Nếu chưa đặt key, chương trình báo lỗi rõ ràng.

Mỗi bước của vòng lặp gọi Qwen để chọn ý định và hành động, sau đó gọi tool tương ứng. `max_steps` giới hạn số lượt model và tool; khi tool lỗi liên tục, `max_repeats` phát hiện cùng lời gọi lặp và dừng để chuyển nhân viên. Kiểm tra: `python -m unittest -v test_agent.py`.



