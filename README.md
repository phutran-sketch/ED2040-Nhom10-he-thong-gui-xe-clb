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
1. Tạo môi trường ảo: `python -m venv venv`
2. Kích hoạt môi trường ảo: `venv\\Scripts\\activate` (Windows) hoặc `source venv/bin/activate` (macOS/Linux).
3. Cài các thư viện được sử dụng trong dự án.
4. Chạy ứng dụng: `streamlit run app.py`

## Tài khoản và dữ liệu mẫu
- Tài khoản mặc định: `admin`
- Mật khẩu mặc định: `admin123`
- UID thẻ mẫu: `CLB001`
- Số dư ban đầu: 50.000 VNĐ

Thông tin đăng nhập mặc định chỉ phục vụ chạy thử; cần thay đổi trước khi triển khai thực tế.

## Đầu đọc thẻ
Ứng dụng hỗ trợ đầu đọc RFID/NFC USB ở chế độ keyboard emulation: thiết bị tự nhập UID vào ô đang được chọn. Đầu đọc dùng COM/Serial hoặc SDK riêng có thể cần tích hợp bổ sung theo model.

## Lưu trữ
Cơ sở dữ liệu SQLite `parking.db` được tạo tự động cạnh tệp chạy ứng dụng khi khởi tạo chương trình. Nên sao lưu dữ liệu định kỳ.

## Tiến độ Project
- Tỷ lệ hoàn thành theo nhóm tự đánh giá: trên 90%.
- Các chức năng chính đã được tích hợp; nhóm cho biết đã chạy thử và các chức năng hoạt động.
- Báo cáo PDF: nhóm xác nhận đã hoàn thành.
- Slide bảo vệ: nhóm xác nhận đã hoàn thành.
- Mức độ sẵn sàng bảo vệ: 🟢 Sẵn sàng.
- Thời điểm dự kiến hoàn thành: chưa xác định ngày cụ thể.
- Khung thời gian có thể tham gia bảo vệ: linh hoạt theo lịch giảng viên.

## Tệp và đường dẫn để giảng viên kiểm tra

| Nội dung | Đường dẫn |
|---|---|
| Toàn bộ Repository và danh sách tệp dự án | [Mở thư mục gốc trên GitHub](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb) |
| Mã nguồn và các tệp trong dự án | [Duyệt các tệp trong Repository](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/tree/main) |
| README – hướng dẫn và thông tin dự án | [README.md](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/blob/main/README.md) |
| Báo cáo tiến độ | [BAO_CAO_TIEN_DO_PROJECT.md](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/blob/main/BAO_CAO_TIEN_DO_PROJECT.md) |
| Minh chứng project: chức năng, kiểm thử, phân công và lịch sử commit | [MINH_CHUNG_PROJECT.md](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/blob/main/MINH_CHUNG_PROJECT.md) |

**Lưu ý về dữ liệu mẫu:** UID `CLB001` được khởi tạo tự động trong quá trình tạo cơ sở dữ liệu. Tệp `parking.db` được sinh ra khi chạy chương trình; không phải tệp dữ liệu mẫu đã được lưu sẵn trong Repository.

## Lưu ý
Đây là Project phục vụ học tập và thử nghiệm. Trước khi vận hành thực tế, cần thay mật khẩu mặc định, kiểm tra phân quyền, sao lưu dữ liệu và kiểm thử với đầu đọc thẻ thực tế.
