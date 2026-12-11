# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Xem các mẫu in) | Không cần nhập thêm | Từng dòng `<i>. <mẫu>` cho toàn bộ `templates` | Không có |
| 2 (Thêm mẫu in) | `text` (`str`, sau `strip` từ `1..200` ký tự) | Thêm vào cuối `templates` và in `Đã thêm mẫu <n>.` | Rỗng hoặc `> 200` ký tự: `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`; sai ngoặc/nháy kép: `Lỗi: <thông báo lỗi đầu tiên>` (danh sách giữ nguyên) |
| 3 (Kiểm tra một mẫu) | `choice` (`str`: `1` đúng/sai, `2` chi tiết lỗi), `text` (`str`) | Cách `1`: `Hợp lệ` / `Không hợp lệ`; cách `2`: `Hợp lệ` nếu `None` | Bẫy 1 (`([)]`): báo vị trí `3`; Bẫy 2 (`"{" "}"` hợp lệ, nháy chưa đóng báo vị trí `"`); Bẫy 3 (`a)(`): báo lỗi đầu ở vị trí `2`; Bẫy 4 (`{[(`): báo ngoặc mở gần cuối ở vị trí `3` |
| Menu chính, menu phụ | `choice` (`str`) | Chạy chức năng tương ứng; chọn `4` in `Đã lưu các mẫu in. Tạm biệt!` và thoát | Menu phụ sai: `Lựa chọn không hợp lệ.`; Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

```text
Khởi tạo templates = make_templates() (3 mẫu mặc định)
Lặp vô hạn:
    In menu chính (1..4) và đọc lựa chọn
    Nếu chọn 1 (Xem mẫu):
        In từng mẫu đánh số từ 1
    Nếu chọn 2 (Thêm mẫu):
        Đọc mẫu mới -> clean() kiểm tra độ dài 1..200 -> check_template()
        Nếu hợp lệ: thêm vào templates và in "Đã thêm mẫu <n>."
        Nếu lỗi ValueError: in "Lỗi: <thông báo>"
    Nếu chọn 3 (Kiểm tra một mẫu):
        Đọc cách kiểm tra (1 hoặc 2); nếu khác báo "Lựa chọn không hợp lệ." và quay lại
        Đọc mẫu (bỏ khoảng trắng hai đầu) -> gọi is_balanced / check_template -> in kết quả
    Nếu chọn 4 (Thoát):
        In lời chào và dừng vòng lặp
    Khác:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

## 3. Chạy tay check_template

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `Giảm (10%]` | `(` (vị trí `6`) | `[('(', 6)]` | Đẩy `(` vào đỉnh |
| `Giảm (10%]` | `]` (vị trí `10`) | `pop()` lấy `('(', 6)` -> rỗng | `']'` cần `'['` nhưng đỉnh là `'('` $\rightarrow$ **`Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`** |
| `([)]` | `(` (vị trí `1`) | `[('(', 1)]` | Đẩy `(` vào đỉnh |
| `([)]` | `[` (vị trí `2`) | `[('(', 1), ('[', 2)]` | Đẩy `[` lên đỉnh |
| `([)]` | `)` (vị trí `3`) | `pop()` lấy `('[', 2)` -> `[('(', 1)]` | `')'` cần `'('` nhưng đỉnh là `'['` $\rightarrow$ **`Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`** |

## 4. Big-O, bộ nhớ

- **Vì sao chỉ đếm số ngoặc là không đủ?** Đếm số lượng ngoặc mở và đóng không kiểm soát được **thứ tự lồng nhau** (`([)]` có 1 `(`, 1 `)`, 1 `[`, 1 `]` nhưng lồng chéo nhau sai quy tắc) và **thứ tự đóng trước mở** (`)(` có số lượng bằng nhau nhưng đóng trước khi mở). Dùng ngăn xếp đảm bảo ngoặc mở sau cùng phải được đóng đầu tiên (LIFO).
- **Big-O theo độ dài mẫu $n$:**
  - Thời gian: **$O(n)$** vì chỉ duyệt mẫu một lượt từ trái sang phải, mỗi thao tác `push`, `pop`, `is_empty` trên `LinkedStack` tốn $O(1)$.
  - Bộ nhớ phụ: **$O(n)$** trong trường hợp xấu nhất.
- **Bộ nhớ ngăn xếp nhiều nhất khi nào?** Khi toàn bộ $n$ ký tự của mẫu đều là ngoặc mở liên tiếp không đóng (ví dụ `"((((...."` hoặc `"{[({[("` dài $n$), lúc đó ngăn xếp phải lưu đồng thời $n$ nút.
