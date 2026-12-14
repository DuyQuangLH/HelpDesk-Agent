# HelpDesk Agent · Buổi 1

Doanh nghiệp hư cấu: **An Nhiên Tech**, cửa hàng bán thiết bị văn phòng.

Năm loại yêu cầu khách thường gửi:

1. Tra trạng thái đơn hàng.
2. Kiểm tra tồn kho sản phẩm.
3. Hỏi thời gian giao hàng.
4. Yêu cầu đổi hoặc trả hàng.
5. Hỏi thông tin bảo hành.

Chạy demo: `python demo.py`. Cần Python 3.10+ và `pip install -r requirements.txt`.
Dữ liệu trong `data/` là dữ liệu giả; demo không gọi API bên ngoài.

## Cách agent chạy

`python demo.py` chạy hoàn toàn offline, không cần API key. Hàm `classify()` trong `agent.py` dùng từ khóa và regex để nhận diện ý định, mã đơn hàng và số điện thoại. Vòng lặp gọi tool đọc JSON rồi trả câu trả lời. Khi tool báo lỗi có thể thử lại, vòng lặp dừng theo `max_steps` hoặc `max_repeats` và chuyển cho nhân viên hỗ trợ.

Đây là bản tối thiểu theo bài lab: chưa dùng LLM và chưa hiểu câu hỏi ngoài các mẫu từ khóa đã định nghĩa. Muốn dùng LLM cần tích hợp model và cung cấp API key tương ứng; demo hiện tại không yêu cầu key.

Kiểm tra điều kiện dừng: `python -m unittest -v test_agent.py`.

