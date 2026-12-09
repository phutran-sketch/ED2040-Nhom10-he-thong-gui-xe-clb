# MINH CHỨNG THỰC HIỆN PROJECT

**Đề tài:** Hệ thống quản lý gửi xe trong câu lạc bộ bằng thẻ từ sử dụng Python, Streamlit và SQLite  
**Repository:** https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb

## 1. Thông tin nhóm

| STT | Thành viên | Mã sinh viên | Nội dung công việc được phân công |
|---|---|---|---|
| 1 | Trần Long Phú | 202511930 | Xây dựng nền tảng chương trình, khởi tạo và kết nối SQLite, cấu trúc dữ liệu, đăng nhập và kiểm tra thông tin thẻ thành viên. |
| 2 | Vi Văn Khương | 202511906 | Xử lý quy trình nhận xe/lấy xe, kiểm tra UID và biển số, ghi nhận thời gian, tính phí 5.000 VNĐ và cập nhật số dư. |
| 3 | Ngô Anh Tú | 202511946 | Quản lý thẻ và nạp tiền, tìm kiếm, xem lịch sử, thống kê và xuất dữ liệu CSV. |

**Lưu ý:** Bảng trên ghi nhận phân công công việc của nhóm. Lịch sử commit hiện có chưa đủ để xác nhận chính xác từng thành viên đã trực tiếp tạo từng phần mã nguồn. Không sử dụng bảng phân công này thay cho bằng chứng tác giả commit.

## 2. Minh chứng sản phẩm trên GitHub

| Nội dung cần kiểm tra | Minh chứng |
|---|---|
| Mã nguồn và toàn bộ tệp dự án | [Mở repository](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb) |
| Danh sách tệp trong nhánh main | [Mở cây thư mục](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/tree/main) |
| Giới thiệu, chức năng, công nghệ và hướng dẫn chạy | [README.md](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/blob/main/README.md) |
| Báo cáo tổng hợp tiến độ | [BAO_CAO_TIEN_DO_PROJECT.md](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/blob/main/BAO_CAO_TIEN_DO_PROJECT.md) |
| Lịch sử cập nhật | [Commits](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/commits/main) |

## 3. Minh chứng các chức năng

Theo mô tả trong README và báo cáo tiến độ, ứng dụng có các nhóm chức năng sau:

1. Đăng nhập và đăng xuất.
2. Quản lý thẻ thành viên, UID và số dư.
3. Nhận xe, lưu UID, biển số và thời gian nhận xe.
4. Lấy xe, đối chiếu UID và biển số với lượt gửi đang hoạt động.
5. Thu phí 5.000 VNĐ/lượt và trừ số dư khi lấy xe hợp lệ.
6. Kiểm tra thẻ không hợp lệ, thông tin không khớp và số dư không đủ.
7. Tìm kiếm, xem lịch sử gửi xe, thống kê và xuất CSV.
8. Lưu trữ dữ liệu bằng SQLite.

**Tệp mô tả chức năng:** [README.md](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/blob/main/README.md).

## 4. Minh chứng chạy thử và kiểm thử

Bảng dưới đây là danh sách tình huống nhóm sử dụng để rà soát chương trình. Trạng thái chạy thử được ghi theo báo cáo của nhóm, không phải kết quả kiểm thử tự động được GitHub xác nhận.

| STT | Tình huống kiểm thử | Kết quả mong đợi | Trạng thái theo báo cáo nhóm |
|---|---|---|---|
| 1 | Đăng nhập đúng tài khoản và mật khẩu | Truy cập được màn hình chính | Nhóm báo cáo đã chạy thử |
| 2 | Đăng nhập sai thông tin | Hiển thị thông báo phù hợp | Nhóm báo cáo đã chạy thử |
| 3 | Nhận xe với UID hợp lệ | Lưu thông tin lượt gửi và thời gian | Nhóm báo cáo đã chạy thử |
| 4 | Nhận xe với UID không hợp lệ | Không tạo lượt gửi hợp lệ | Nhóm báo cáo đã chạy thử |
| 5 | Nhận trùng xe đang gửi | Cảnh báo hoặc từ chối lượt trùng | Nhóm báo cáo đã chạy thử |
| 6 | Lấy xe với UID và biển số khớp | Hoàn tất lấy xe và tính phí | Nhóm báo cáo đã chạy thử |
| 7 | Lấy xe với biển số không khớp | Từ chối thao tác không hợp lệ | Nhóm báo cáo đã chạy thử |
| 8 | Số dư không đủ | Thông báo và không trừ tiền sai | Nhóm báo cáo đã chạy thử |
| 9 | Tra cứu lịch sử gửi xe | Hiển thị dữ liệu phù hợp | Nhóm báo cáo đã chạy thử |
| 10 | Thống kê và xuất CSV | Hiển thị thống kê/tạo dữ liệu xuất | Nhóm báo cáo đã chạy thử |

**Để tăng độ tin cậy của minh chứng:** Nhóm nên bổ sung ảnh chụp màn hình chạy thật cho các tình huống trên vào thư mục `docs/minh-chung/`, kèm tên tệp dễ nhận biết, ví dụ `01-dang-nhap.png`, `02-nhan-xe.png`, `03-lay-xe.png`, `04-lich-su.png`, `05-thong-ke.png`. Chỉ đưa ảnh chụp thực tế của chương trình, không dùng ảnh minh họa thay cho kết quả chạy.

## 5. Minh chứng lịch sử cập nhật GitHub

Các commit sau được tìm thấy trong lịch sử repository tại thời điểm lập tệp:

| Nội dung commit | Mã commit | Liên kết |
|---|---|---|
| Tải các tệp dự án lên GitHub | `2cca469a9767c8b43833dc866410c7ca7625f1df` | [Xem commit](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/commit/2cca469a9767c8b43833dc866410c7ca7625f1df) |
| Hoàn thiện README và thông tin nhóm | `954e8d06ae80c99f26382861b1b10b14731d4446` | [Xem commit](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/commit/954e8d06ae80c99f26382861b1b10b14731d4446) |
| Bổ sung báo cáo tiến độ | `12b3ea90ad4f61e199d1acb14be68b62b380ea69` | [Xem commit](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/commit/12b3ea90ad4f61e199d1acb14be68b62b380ea69) |
| Bổ sung liên kết kiểm tra cho giảng viên | `8758f6002c2552661c52bb7bfe199be4ede8999a` | [Xem commit](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/commit/8758f6002c2552661c52bb7bfe199be4ede8999a) |
| Cập nhật liên kết repository và tài liệu | `ce01e9683fdaa80bfca114dcf2551ab263c75fb1` | [Xem commit](https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb/commit/ce01e9683fdaa80bfca114dcf2551ab263c75fb1) |

Các commit được liệt kê là minh chứng cho những lần cập nhật đã quan sát được. Chúng không tự chứng minh toàn bộ phần việc của từng thành viên.

## 6. Hạn chế và nội dung cần bổ sung

- Cần bổ sung ảnh chụp màn hình chương trình chạy thực tế vào thư mục minh chứng.
- Cần lưu kết quả kiểm thử cụ thể, gồm dữ liệu đầu vào, kết quả đầu ra và trạng thái đạt/chưa đạt.
- Cần xác nhận việc thử nghiệm với đầu đọc RFID/NFC thực tế; README hiện mô tả chế độ USB keyboard emulation và lưu ý đầu đọc COM/Serial hoặc SDK riêng có thể cần tích hợp thêm.
- Cần rà soát lịch sử commit/PR theo tài khoản GitHub của từng thành viên nếu muốn chứng minh đóng góp cá nhân.
- Cần thay đổi mật khẩu mặc định và kiểm tra bảo mật trước khi triển khai thực tế.

## 7. Đánh giá chung

Theo báo cáo tự đánh giá của nhóm, Project đã hoàn thành trên 90%, các chức năng chính đã được tích hợp và nhóm đã chạy thử. Tỷ lệ này là đánh giá nội bộ của nhóm, không phải số liệu được GitHub tự động đo lường.

**Đường dẫn repository:** https://github.com/phutran-sketch/ED2040-Nhom10-he-thong-gui-xe-clb
