# BÁO CÁO TỔNG HỢP TIẾN ĐỘ THỰC HIỆN PROJECT

## I. Thông tin chung

**Tên đề tài:** Xây dựng hệ thống quản lý gửi xe trong câu lạc bộ bằng thẻ từ sử dụng Python và Streamlit.

| STT | Thành viên | Mã sinh viên |
|---|---|---|
| 1 | Trần Long Phú | 202511930 |
| 2 | Vi Văn Khương | 202511906 |
| 3 | Ngô Anh Tú | 202511946 |

**GitHub Repository:** https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb

## II. Tỷ lệ hoàn thành và chức năng đã triển khai

**Tỷ lệ hoàn thành theo nhóm tự đánh giá: Trên 90%.**

1. Đăng nhập và đăng xuất.
2. Quản lý thẻ thành viên, UID và số dư.
3. Nhận xe, lưu UID, biển số và thời gian nhận xe.
4. Lấy xe, đối chiếu UID và biển số với lượt gửi đang hoạt động.
5. Tính phí cố định 5.000 VNĐ/lượt và trừ số dư khi lấy xe hợp lệ.
6. Kiểm tra thẻ không hợp lệ, thông tin không khớp và số dư không đủ.
7. Lưu trữ dữ liệu bằng SQLite.
8. Tìm kiếm, tra cứu lịch sử gửi xe.
9. Thống kê và xuất lịch sử ra CSV.

## III. Tình trạng tích hợp, chạy thử và kiểm thử

- Các chức năng chính đã được tích hợp trong ứng dụng Python sử dụng Streamlit.
- Theo thông tin nhóm cung cấp, chương trình đã được chạy thử và các chức năng hoạt động.
- Chương trình có xử lý các trường hợp dữ liệu không hợp lệ và không thực hiện trừ tiền khi thông tin lấy xe không đạt yêu cầu.
- Ứng dụng hỗ trợ đầu đọc RFID/NFC USB ở chế độ keyboard emulation. Việc kiểm thử với đầu đọc thực tế cần được xác nhận theo thiết bị nhóm sử dụng.

## IV. Tiến độ hồ sơ

| Hạng mục | Tình trạng |
|---|---|
| Mã nguồn và chức năng chính | Đã hoàn thiện các chức năng chính |
| README | Đã cập nhật đường dẫn kiểm tra |
| Dữ liệu mẫu | Có UID mẫu được khởi tạo khi chạy chương trình |
| Báo cáo PDF | Nhóm xác nhận đã hoàn thành |
| Slide bảo vệ | Nhóm xác nhận đã hoàn thành |
| Báo cáo sử dụng AI | Chưa có thông tin xác nhận |
| Minh chứng đóng góp GitHub của từng thành viên | Cần rà soát lịch sử commit/PR |

## V. Đường dẫn sản phẩm để giảng viên kiểm tra

- **Repository:** https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb
- **Thư mục gốc và danh sách tệp:** https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/tree/main
- **README:** https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/blob/main/README.md
- **Báo cáo tiến độ:** https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/blob/main/BAO_CAO_TIEN_DO_PROJECT.md

**Lưu ý:** UID mẫu `CLB001` được khởi tạo tự động khi chương trình tạo cơ sở dữ liệu. Tệp `parking.db` phát sinh khi chạy ứng dụng, không phải tệp dữ liệu mẫu được lưu sẵn trên GitHub. Giảng viên có thể mở Repository để xem các tệp mã nguồn hiện có.

## VI. Khó khăn, vướng mắc cần hỗ trợ

- Tiếp tục rà soát tính ổn định và khả năng tương thích với đầu đọc thẻ thực tế.
- Kiểm tra các tình huống phát sinh trong quá trình trình diễn.
- Chuẩn bị nội dung thuyết trình và câu trả lời phản biện.
- Hoàn thiện hoặc xác nhận các minh chứng hồ sơ còn thiếu nếu giảng viên yêu cầu.

## VII. Mức độ sẵn sàng bảo vệ

**🟢 SẴN SÀNG**

Theo đánh giá của nhóm, Project đã hoàn thành trên 90%, các chức năng chính đã được triển khai và chạy thử. Báo cáo PDF và slide bảo vệ đã hoàn thành theo xác nhận của nhóm. Nhóm sẵn sàng tham gia bảo vệ theo lịch của giảng viên.

## VIII. Thời gian dự kiến

- **Thời điểm dự kiến hoàn thành:** Chưa xác định ngày cụ thể.
- **Khung thời gian có thể tham gia bảo vệ:** Linh hoạt theo lịch sắp xếp của giảng viên.

## IX. Cam kết

Nhóm cam kết báo cáo phản ánh tình hình thực tế tại thời điểm cập nhật. Các nội dung chưa có thông tin xác nhận được ghi rõ để nhóm tiếp tục rà soát, không mặc định là đã hoàn thành.

**Đại diện nhóm:** Trần Long Phú – 202511930.
