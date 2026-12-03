# Làm thẻ tên nhân viên SEKIN

Mở: https://haiphongdao.github.io/the-ten-sekin/ (Chrome / Edge, máy tính hoặc điện thoại).

- Nhập danh sách: dán 3 cột từ Excel, hoặc dòng kiểu `Họ tên-Chức vụ-SS-XXX-1234`.
- Ảnh hàng loạt: đặt tên file theo mã số hoặc họ tên để tự ghép.
- Xuất PNG từng thẻ, ZIP cả loạt, hoặc in A4 10 thẻ/trang (in tỉ lệ 100%).

Dữ liệu (tên, ảnh) chỉ lưu trong trình duyệt của người dùng, không gửi lên máy chủ nào.
Đổi máy thì dùng nút Sao lưu / Khôi phục.

Sửa app: sửa `src/app.html`, chạy `python build.py` (cần Pillow), rồi commit `index.html`.
