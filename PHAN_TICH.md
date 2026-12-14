# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các mẫu in | Chọn `1` (chuỗi) | In lần lượt `1. ...`, `2. ...` theo thứ tự trong `templates` | Không có |
| 2. Thêm mẫu in | Chọn `2` + chuỗi mẫu in (`str`) | `Đã thêm mẫu <n>.` và thêm vào `templates` | Rỗng / >200 ký tự: `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`; sai ngoặc/nháy: `Lỗi: <thông báo check_template>` |
| 3. Kiểm tra một mẫu | Chọn `3` + chế độ (`1` hoặc `2`) + chuỗi mẫu (`str`) | Chế độ 1: `Hợp lệ`; Chế độ 2: `Hợp lệ` | Chế độ 1 sai: `Không hợp lệ`; Chế độ 2 sai: 1 trong 4 thông báo lỗi đầu tiên; nhập sai chế độ: `Lựa chọn không hợp lệ.`; mẫu rỗng/>200 ký tự: `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự` |
| 4. Thoát | Chọn `4` | `Đã lưu các mẫu in. Tạm biệt!` và thoát vòng lặp | Nhập menu chính khác `1–4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `templates = make_templates()`.
2. Lặp vô hạn: in menu chính (`show_menu()`) và đọc `choice`.
3. Rẽ nhánh theo `choice`:
   - `1`: duyệt `templates` in theo chỉ số từ 1.
   - `2`: đọc mẫu, gọi `add_template(templates, raw_text)` (bọc `try/except ValueError` để không dừng chương trình).
   - `3`: hỏi chế độ `1` hoặc `2`; nếu hợp lệ thì gọi `clean(raw_text)` rồi gọi `is_balanced` (chế độ `1`) hoặc `check_template` (chế độ `2`).
   - `4`: in lời chào tạm biệt và `break`.
   - Khác `1–4`: báo lỗi lựa chọn và lặp lại.

## 3. Chạy tay check_template

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `Giảm (10%]` | `(` (vị trí 6) | `[ ('(', 6) ]` | Tiếp tục |
| `Giảm (10%]` | `]` (vị trí 10) | Pop `('(', 6)` -> rỗng | Không khớp: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6` |
| `([)]` | `(` (vị trí 1) | `[ ('(', 1) ]` | Tiếp tục |
| `([)]` | `[` (vị trí 2) | `[ ('(', 1), ('[', 2) ]` | Tiếp tục |
| `([)]` | `)` (vị trí 3) | Pop `('[', 2)` -> `[ ('(', 1) ]` | Không khớp: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2` |

## 4. Big-O, bộ nhớ

- **Vì sao chỉ đếm số ngoặc là không đủ?** Vì đếm số lượng chỉ biết tổng số ngoặc mở bằng tổng số ngoặc đóng, không kiểm tra được **thứ tự lồng nhau** (`([)]` có 1 `(`, 1 `)`, 1 `[`, 1 `]` nhưng lồng sai thứ tự) và không biết **vị trí lỗi đầu tiên** để sửa.
- **Big-O thời gian:** Với mẫu dài $n$ ký tự, `check_template` duyệt đúng 1 lượt từ trái sang phải; mỗi thao tác `push`, `pop`, `is_empty` trên `LinkedStack` tốn $O(1)$ $\Rightarrow$ tổng thời gian **$O(n)$**.
- **Bộ nhớ ngăn xếp nhiều nhất khi nào?** Khi toàn bộ $n$ ký tự đều là ngoặc mở liên tiếp (ví dụ `((([[{{...`), khi đó ngăn xếp chứa tối đa $n$ nút $\Rightarrow$ bộ nhớ phụ **$O(n)$**.
