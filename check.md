
# PHÂN TÍCH - SAPO PRINT TEMPLATE CLI

## 1. Mục tiêu

Xây dựng chương trình kiểm tra mẫu in hóa đơn Sapo.

Chương trình sử dụng LinkedStack để kiểm tra:
- Ngoặc tròn: ()
- Ngoặc vuông: []
- Ngoặc nhọn: {}
- Nháy kép: ""

Các ngoặc nằm bên trong nháy kép không được kiểm tra.

Vị trí ký tự bắt đầu từ 1.

## 2. Input và Output

### Chức năng 1: Xem các mẫu in

Input:
- Người dùng chọn 1.

Output:
- Hiển thị toàn bộ mẫu in hiện có.
- Đánh số thứ tự từ 1.

### Chức năng 2: Thêm mẫu in

Input:
- Người dùng chọn 2.
- Nhập nội dung mẫu in.

Điều kiện:
- Sau khi strip, mẫu phải có từ 1 đến 200 ký tự.
- Các loại ngoặc phải đóng đúng thứ tự.
- Nháy kép phải có cặp.

Output:
- Hợp lệ: thêm mẫu vào danh sách.
- Không hợp lệ: báo lỗi cụ thể và không thêm.

### Chức năng 3: Kiểm tra một mẫu

Input:
- Người dùng chọn 3.
- Chọn chế độ kiểm tra 1 hoặc 2.
- Nhập mẫu in.

Chế độ 1:
- Chỉ hiển thị Hợp lệ hoặc Không hợp lệ.

Chế độ 2:
- Nếu hợp lệ: Hợp lệ.
- Nếu sai: hiển thị lỗi đầu tiên và vị trí.

### Chức năng 4: Thoát

Input:
- Người dùng chọn 4.

Output:
- Thoát chương trình.

## 3. Thuật toán kiểm tra ngoặc

Sử dụng LinkedStack.

Mỗi phần tử trong Stack là tuple:

(ngoặc_mở, vị_trí)

Ví dụ:
('{', 7)

Các bước:

1. Khởi tạo Stack rỗng.
2. Duyệt từng ký tự từ trái sang phải.
3. Nếu gặp dấu nháy kép:
   - Chuyển trạng thái trong/ngoài chuỗi.
   - Lưu vị trí nháy mở.
4. Nếu đang ở trong nháy kép:
   - Bỏ qua các ký tự khác.
5. Nếu gặp ngoặc mở:
   - Push ký tự và vị trí vào Stack.
6. Nếu gặp ngoặc đóng:
   - Nếu Stack rỗng: báo không có dấu mở.
   - Nếu không đúng cặp: báo không khớp và vị trí ngoặc mở.
   - Nếu đúng cặp: Pop khỏi Stack.
7. Khi kết thúc:
   - Nếu nháy kép chưa đóng: báo vị trí nháy mở.
   - Nếu Stack chưa rỗng: báo ngoặc mở trên đỉnh.
   - Nếu Stack rỗng: mẫu hợp lệ.

## 4. Chạy tay thuật toán

### Trường hợp 1: Giảm (10%]

Vị trí:

G = 1
i = 2
ả = 3
m = 4
khoảng trắng = 5
( = 6
1 = 7
0 = 8
% = 9
] = 10

| Ký tự | Vị trí | Thao tác | Stack |
|---|---:|---|---|
| ( | 6 | Push ('(', 6) | [('(', 6)] |
| ] | 10 | Không khớp | [('(', 6)] |

Kết quả:

Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6

### Trường hợp 2: ([)]

| Ký tự | Vị trí | Thao tác | Stack |
|---|---:|---|---|
| ( | 1 | Push ('(', 1) | [('(', 1)] |
| [ | 2 | Push ('[', 2) | [('(', 1), ('[', 2)] |
| ) | 3 | Không khớp | [('(', 1), ('[', 2)] |

Kết quả:

Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2

Ký tự ] ở vị trí 4 không được xét vì thuật toán đã tìm thấy lỗi đầu tiên.

## 5. Các Edge Cases

### Bẫy 1: Đúng số lượng nhưng sai thứ tự

Input:
([)]

Output:
Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2

### Bẫy 2: Ngoặc trong nháy kép

Input:
"{" "}"

Kết quả:
Hợp lệ

Nếu nháy kép chưa đóng:

Input:
"abc

Output:
Vị trí 1: dấu nháy kép chưa được đóng

### Bẫy 3: Lỗi đầu tiên

Input:
a)(

Output:
Vị trí 2: dấu ')' không có dấu mở

Không báo ngoặc mở ở vị trí 3 vì lỗi đóng xuất hiện trước.

### Bẫy 4: Còn nhiều ngoặc mở

Input:
{[(

Stack sau khi duyệt:
[('{', 1), ('[', 2), ('(', 3)]

Output:
Vị trí 3: dấu '(' chưa được đóng

Vì peek lấy ngoặc mở gần cuối nhất.

### Bẫy 5: Dữ liệu sai

- Mẫu trống: báo lỗi độ dài.
- Mẫu dài hơn 200 ký tự: báo lỗi độ dài.
- Menu chính sai: báo lỗi.
- Menu phụ sai: báo lỗi.
- Không thêm mẫu không hợp lệ.

## 6. Vì sao chỉ đếm ngoặc không đủ?

Phương pháp đếm chỉ kiểm tra số lượng ngoặc mở và đóng.

Ví dụ:

([)]

Số lượng:
- 1 ngoặc (
- 1 ngoặc )
- 1 ngoặc [
- 1 ngoặc ]

Số lượng mở và đóng bằng nhau nhưng thứ tự sai.

Stack giải quyết vấn đề này bằng nguyên tắc LIFO:
Last In, First Out.

Ngoặc mở gần nhất phải được đóng trước.

## 7. Độ phức tạp Big-O

Gọi n là độ dài mẫu in.

| Thao tác | Độ phức tạp |
|---|---|
| push | O(1) |
| pop | O(1) |
| peek | O(1) |
| is_empty | O(1) |
| size | O(1) |
| check_template | O(n) |
| is_balanced | O(n) |

Độ phức tạp thời gian:

O(n)

Vì thuật toán duyệt chuỗi tối đa một lần.

Độ phức tạp bộ nhớ:

O(n)

Trong trường hợp xấu nhất, tất cả ký tự đều là ngoặc mở.

Ví dụ:

((((((((

Khi đó Stack phải lưu toàn bộ n ngoặc mở.

Bộ nhớ tối đa của Stack là O(n).

## 8. Vì sao sử dụng LinkedStack?

LinkedStack có đỉnh tại head.

Ưu điểm:
- Push O(1).
- Pop O(1).
- Peek O(1).
- Không phải dịch chuyển phần tử.
- Kích thước linh hoạt.

Không sử dụng list Python làm Stack trong thuật toán kiểm tra ngoặc vì đề bài yêu cầu cài đặt bằng danh sách liên kết.
