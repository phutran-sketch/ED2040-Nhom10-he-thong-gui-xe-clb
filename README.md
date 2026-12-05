# Hệ thống quản lý gửi xe câu lạc bộ bằng thẻ từ

Ứng dụng quản lý lượt gửi xe trong câu lạc bộ, xây dựng bằng Python, Streamlit và SQLite.

## Thành viên thực hiện
| STT | Họ và tên | Mã sinh viên |
|---|---|---|
| 1 | Trần Long Phú | 202511930 |
| 2 | Vi Văn Khương | 202511906 |
| 3 | Ngô Anh Tú | 202511946 |

## Chức năng chính
- Đăng nhập và đăng xuất hệ thống.
- Quản lý thẻ thành viên: tạo UID, thông tin thành viên và nạp tiền.
- Nhận xe: ghi nhận UID thẻ, biển số và thời gian nhận xe.
- Lấy xe: đối chiếu UID và biển số với lượt gửi đang hoạt động.
- Thu phí cố định 5.000 VNĐ/lượt và trừ số dư khi lấy xe hợp lệ.
- Kiểm tra thẻ không hợp lệ, biển số không khớp, lượt gửi không tồn tại và số dư không đủ.
- Tra cứu lịch sử gửi xe, thống kê và tải dữ liệu CSV.
- Lưu dữ liệu bằng SQLite.

## Công nghệ
- Python 3.9 trở lên
- Streamlit
- SQLite

## Cài đặt và chạy
1. Tạo môi trường ảo: python -m venv venv
2. Kích hoạt môi trường ảo: venv\\Scripts\\activate (Windows) hoặc source venv/bin/activate (macOS/Linux).
3. Cài thư viện: pip install -r requirements.txt
4. Chạy ứng dụng: streamlit run app.py

## Tài khoản và dữ liệu mẫu
- Tài khoản mặc định: admin
- Mật khẩu mặc định: admin123
- UID thẻ mẫu: CLB001
- Số dư ban đầu: 50.000 VNĐ

Thông tin đăng nhập mặc định chỉ phục vụ chạy thử; cần thay đổi trước khi triển khai thực tế.

## Đầu đọc thẻ
Ứng dụng hỗ trợ đầu đọc RFID/NFC USB ở chế độ keyboard emulation: thiết bị tự nhập UID vào ô đang được chọn. Đầu đọc dùng COM/Serial hoặc SDK riêng có thể cần tích hợp bổ sung theo model.

## Lưu trữ
Cơ sở dữ liệu SQLite parking.db được tạo tự động cạnh app.py. Nên sao lưu dữ liệu định kỳ.

## Tiến độ Project
- Tỷ lệ hoàn thành theo nhóm tự đánh giá: trên 90%.
- Các chức năng chính đã được tích hợp; nhóm cho biết đã chạy thử và các chức năng hoạt động.
- Báo cáo PDF: đã hoàn thành.
- Slide bảo vệ: đã hoàn thành.
- Mức độ sẵn sàng bảo vệ: 🟢 Sẵn sàng.
- Thời điểm dự kiến hoàn thành: chưa xác định ngày cụ thể.
- Khung thời gian có thể tham gia bảo vệ: linh hoạt theo lịch giảng viên.

Xem báo cáo tổng hợp tại BAO_CAO_TIEN_DO_PROJECT.md.

## Lưu ý
Đây là Project phục vụ học tập và thử nghiệm. Trước khi vận hành thực tế, cần thay mật khẩu mặc định, kiểm tra phân quyền, sao lưu dữ liệu và kiểm thử với đầu đọc thẻ thực tế.