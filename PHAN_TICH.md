# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)                       | Kết quả in ra khi hợp lệ                                                  | Thông báo trong các bẫy                                                                                     |
| --------- | ----------------------------------------- | ------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| 1         | Không nhập dữ liệu                        | In từng đơn kèm số thứ tự, rồi `Tổng: <n> đơn, thu hộ <tổng tiền>`        | Danh sách rỗng: `Danh sách đơn đang trống.`                                                                 |
| 2         | Mã, người nhận, quận, tiền thu hộ (chuỗi) | `Đã thêm đơn <mã>. Hiện có <n> đơn.`                                      | In `Lỗi: <thông báo>`; mã trống, mã trùng, người nhận trống, quận trống, tiền không phải số nguyên không âm |
| 3         | Mã đơn (chuỗi)                            | `Tìm thấy: <đơn> (đã so sánh <k> mã).`                                    | `Không tìm thấy đơn <mã> (đã so sánh <k> mã).`; bỏ khoảng trắng và không phân biệt hoa thường               |
| 4         | Tên quận (chuỗi)                          | `Quận <tên> có <k> đơn.`                                                  | Quận rỗng: `Lỗi: Quận không được để trống`; tra cứu không phân biệt hoa thường                              |
| Menu      | Lựa chọn từ 1 đến 5 (chuỗi)               | Gọi đúng chức năng đã chọn; `5` thoát với `Đã lưu ca làm việc. Tạm biệt!` | `abc`, `7`, `2.5`, Enter rỗng: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại             |

## 2. Luồng chương trình

1. Tạo danh sách đơn bằng `make_orders()`
2. In menu chính
3. Đọc lựa chọn, bỏ khoảng trắng hai đầu
4. Với lựa chọn `1`, duyệt và in danh sách cùng tổng tiền
5. Với lựa chọn `2`, đọc 4 dữ liệu; gọi `add_order()`; bắt `ValueError` và in lỗi hoặc kết quả thêm
6. Với lựa chọn `3`, đọc mã; chuẩn hóa khi tra cứu; in đơn tìm thấy hoặc mã không tìm thấy cùng số lần so sánh
7. Với lựa chọn `4`, đọc quận; quận rỗng báo lỗi, còn lại đếm và in kết quả
8. Với lựa chọn `5`, in thông báo kết thúc và thoát vòng lặp
9. Với lựa chọn khác, in thông báo không hợp lệ rồi quay lại bước 2

Mã giả:

```text
orders = make_orders()
while true:
    show_menu()
    choice = read_line().strip()
    if choice == "1": show_orders(orders)
    else if choice == "2": add_menu(orders)
    else if choice == "3": find_menu(orders)
    else if choice == "4": district_menu(orders)
    else if choice == "5":
        print("Đã lưu ca làm việc. Tạm biệt!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
```

## 3. Số lần so sánh của tra cứu

| Trường hợp  | 5 đơn mẫu | n đơn |
| ----------- | --------- | ----- |
| Mã ở đầu    | 1         | 1     |
| Mã ở cuối   | 5         | n     |
| Mã không có | 5         | n     |

- Tốt nhất: 1 lần so sánh, xảy ra khi mã cần tìm đứng đầu danh sách
- Xấu nhất: n lần so sánh, xảy ra khi mã đứng cuối hoặc không có trong danh sách
- Số bước tăng theo tuyến tính với kích thước danh sách

## 4. Big-O

| Chức năng                     | Big-O thời gian | Lý do                                                       |
| ----------------------------- | --------------- | ----------------------------------------------------------- |
| 1. Xem danh sách và tổng tiền | O(n)            | Duyệt toàn bộ đơn để in và cộng tổng                        |
| 2. Thêm đơn mới               | O(n)            | Kiểm tra trùng mã trên toàn danh sách, sau đó thêm vào cuối |
| 3. Tra cứu theo mã            | O(n)            | Duyệt từ đầu đến chỗ tìm thấy hoặc hết danh sách            |
| 4. Đếm theo quận              | O(n)            | Duyệt toàn bộ đơn để đếm quận khớp                          |
