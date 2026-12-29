# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem kho | Không cần nhập thêm | In danh sách sản phẩm theo vị trí từ 0, gồm mã và tên | Kho rỗng: không có dòng sản phẩm nào |
| 2. Tra mã sản phẩm | Mã sản phẩm (str) | `Tìm thấy <mã> | <tên> ở vị trí <i> (<k> lần xét)` | Mã sai định dạng: `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`; mã không tồn tại: `Không có <mã> (<k> lần xét)`; kho rỗng: không có với 0 lần xét |
| 3. Thêm sản phẩm | Mã sản phẩm (str), tên sản phẩm (str) | `Đã thêm <mã> ở vị trí <i>` | Mã sai: `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`; mã trùng: `Lỗi: Mã sản phẩm đã có: <mã>`; tên rỗng hoặc dài hơn 30 ký tự: `Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự` |
| 4. Thoát | Không cần nhập thêm | `Kho có <n> sản phẩm. Tạm biệt!` | Không có |

Các quy tắc dữ liệu:
- Mã sản phẩm có dạng PNJ và 4 chữ số.
- Mã không phân biệt chữ hoa, chữ thường; khi xử lý chuyển về chữ hoa.
- Mã sản phẩm không được trùng nhau.
- Tên sản phẩm phải có từ 1 đến 30 ký tự.
- Danh sách luôn được sắp xếp tăng dần theo mã sản phẩm.

## 2. Luồng chương trình

### 2.1. Khởi tạo

1. Gọi `make_stock()` để tạo danh sách 7 sản phẩm mẫu.
2. Danh sách đã được sắp xếp tăng dần theo mã.
3. Hiển thị menu chính.
4. Nhận lựa chọn của người dùng.

### 2.2. Xử lý lựa chọn

- Nếu chọn 1:
  - Duyệt danh sách bằng vòng lặp.
  - In vị trí, mã và tên từng sản phẩm.

- Nếu chọn 2:
  - Nhập mã sản phẩm.
  - Kiểm tra định dạng mã bằng `check_code()`.
  - Chuyển mã về chữ hoa.
  - Gọi `find_item()` để tìm kiếm nhị phân.
  - Nếu tìm thấy, in mã, tên, vị trí và số lần xét.
  - Nếu không tìm thấy, in thông báo không có và số lần xét.
  - Nếu mã sai định dạng, in thông báo lỗi.

- Nếu chọn 3:
  - Nhập mã và tên sản phẩm.
  - Gọi `add_item()`.
  - Kiểm tra định dạng mã và tên.
  - Dùng `insert_position()` tìm vị trí chèn bằng tìm kiếm nhị phân.
  - Kiểm tra mã đã tồn tại hay chưa.
  - Nếu hợp lệ, chèn sản phẩm vào đúng vị trí.
  - Nếu không hợp lệ, in thông báo lỗi và giữ nguyên danh sách.

- Nếu chọn 4:
  - In tổng số sản phẩm hiện có.
  - Kết thúc chương trình.

- Nếu lựa chọn khác:
  - In thông báo lựa chọn không hợp lệ.
  - Tiếp tục hiển thị menu.

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

### 3.1. Giải thuật tìm kiếm nhị phân

Tìm kiếm nhị phân hoạt động trên danh sách đã được sắp xếp.

Các bước thực hiện:

**B1:** Khởi tạo:
- `lo = 0`: vị trí đầu tiên.
- `hi = len(items) - 1`: vị trí cuối cùng.
- `count = 0`: số lần xét.

**B2:** Kiểm tra điều kiện `lo <= hi`. Nếu sai thì kết thúc và trả về `(None, count)`.

**B3:** Tính vị trí giữa:

`mid = (lo + hi) // 2`

**B4:** Tăng số lần xét lên 1 vì đang xét `items[mid]`.

**B5:** So sánh mã cần tìm với mã tại vị trí giữa:
- Nếu bằng nhau: trả về `(mid, count)`.
- Nếu mã cần tìm lớn hơn: tìm ở nửa bên phải, cập nhật `lo = mid + 1`.
- Nếu mã cần tìm nhỏ hơn: tìm ở nửa bên trái, cập nhật `hi = mid - 1`.

**B6:** Quay lại B2 để tiếp tục tìm kiếm.

### 3.2. Lưu đồ thuật toán

```text
       BẮT ĐẦU
           |
           v
   lo = 0, hi = n - 1
       count = 0
           |
           v
       lo <= hi ?
        /     \
      Sai     Đúng
       |        |
       v        v
 Trả None   mid = (lo+hi)//2
 count         |
       |       v
       |    count += 1
       |       |
       |       v
       |   items[mid] == code?
       |      /       \
       |    Đúng      Sai
       |     |          |
       |     v          v
       |  Trả mid    items[mid] < code?
       |  và count     /       \
       |             Đúng      Sai
       |              |         |
       |              v         v
       |          lo=mid+1  hi=mid-1
       |              |         |
       |              +----+----+
       |                   |
       +-------------------+
                 |
                 v
              KẾT THÚC
```

### 3.3. Chạy tay tìm PNJ1003

Danh sách ban đầu:

| Vị trí | Mã |
|---|---|
| 0 | PNJ1003 |
| 1 | PNJ1008 |
| 2 | PNJ1012 |
| 3 | PNJ1017 |
| 4 | PNJ1021 |
| 5 | PNJ1026 |
| 6 | PNJ1030 |

Mã cần tìm: `PNJ1003`

| Lần xét | lo | hi | mid | items[mid] | Kết quả so sánh |
|---|---:|---:|---:|---|---|
| 1 | 0 | 6 | 3 | PNJ1017 | PNJ1003 nhỏ hơn, hi = 2 |
| 2 | 0 | 2 | 1 | PNJ1008 | PNJ1003 nhỏ hơn, hi = 0 |
| 3 | 0 | 0 | 0 | PNJ1003 | Tìm thấy |

Kết quả:

`Tìm thấy PNJ1003 | Nhẫn vàng 18K ở vị trí 0 (3 lần xét)`

### 3.4. Chạy tay tìm PNJ1030

Mã cần tìm: `PNJ1030`

| Lần xét | lo | hi | mid | items[mid] | Kết quả so sánh |
|---|---:|---:|---:|---|---|
| 1 | 0 | 6 | 3 | PNJ1017 | PNJ1030 lớn hơn, lo = 4 |
| 2 | 4 | 6 | 5 | PNJ1026 | PNJ1030 lớn hơn, lo = 6 |
| 3 | 6 | 6 | 6 | PNJ1030 | Tìm thấy |

Kết quả:

`Tìm thấy PNJ1030 | Vòng tay bạc ở vị trí 6 (3 lần xét)`

### 3.5. Chạy tay tìm PNJ1020

Mã cần tìm: `PNJ1020`

| Lần xét | lo | hi | mid | items[mid] | Kết quả so sánh |
|---|---:|---:|---:|---|---|
| 1 | 0 | 6 | 3 | PNJ1017 | PNJ1020 lớn hơn, lo = 4 |
| 2 | 4 | 6 | 5 | PNJ1026 | PNJ1020 nhỏ hơn, hi = 4 |
| 3 | 4 | 4 | 4 | PNJ1021 | PNJ1020 nhỏ hơn, hi = 3 |

Lúc này `lo = 4`, `hi = 3`, điều kiện `lo <= hi` sai nên vòng lặp kết thúc.

Kết quả:

`Không có PNJ1020 (3 lần xét)`

## 4. Vì sao lo <= hi; vì sao vòng lặp dừng

### 4.1. Vì sao phải dùng lo <= hi?

Điều kiện `lo <= hi` cho phép thuật toán tiếp tục tìm kiếm khi đoạn tìm kiếm chỉ còn đúng một phần tử.

Ví dụ tìm mã đầu tiên `PNJ1003`:

Sau hai lần xét:
- `lo = 0`
- `hi = 0`

Nếu sử dụng điều kiện `lo < hi`, ta có `0 < 0` là sai. Vòng lặp kết thúc ngay và không xét vị trí 0.

Khi đó thuật toán kết luận không tìm thấy dù mã thực sự tồn tại.

Vì vậy phải sử dụng:

`while lo <= hi:`

để xét cả trường hợp đoạn tìm kiếm chỉ còn một phần tử.

### 4.2. Vì sao vòng lặp luôn dừng?

Ở mỗi lần lặp, thuật toán đều loại bỏ vị trí giữa và một nửa đoạn tìm kiếm.

Có hai trường hợp:

- Nếu `items[mid][0] < code`, cập nhật `lo = mid + 1`.
- Nếu `items[mid][0] > code`, cập nhật `hi = mid - 1`.

Do đó đoạn tìm kiếm luôn nhỏ dần sau mỗi lần xét.

Đoạn tìm kiếm ban đầu có hữu hạn phần tử. Sau mỗi lần lặp, số phần tử giảm ít nhất một và thường giảm khoảng một nửa.

Cuối cùng sẽ xảy ra một trong hai trường hợp:
1. Tìm thấy mã cần tìm và trả về ngay.
2. `lo > hi`, đoạn tìm kiếm không còn phần tử nào và thuật toán kết luận không tìm thấy.

Vì vậy vòng lặp luôn kết thúc, không bị lặp vô hạn.

## 5. Số lần xét nhiều nhất và Big-O

### 5.1. Số lần xét nhiều nhất

Với danh sách có `n` mã sản phẩm, tìm kiếm nhị phân chia đoạn tìm kiếm thành hai nửa sau mỗi lần xét.

Số lần xét tối đa trong trường hợp xấu nhất là:

`floor(log2(n)) + 1` với n > 0.

Ví dụ:

| Số mã (n) | Số lần xét tối đa |
|---:|---:|
| 1 | 1 |
| 7 | 3 |
| 100 | 7 |
| 1.000 | 10 |
| 9.000 | 14 |
| 20.000 | 15 |

Với 9.000 mã:

`floor(log2(9000)) + 1 = 13 + 1 = 14 lần xét.`

Vì vậy 20.000 lần tra cứu trên 9.000 mã vẫn đáp ứng yêu cầu tối đa 14 lần xét cho mỗi lần tra.

### 5.2. Độ phức tạp của tra cứu

Hàm `find_item()` sử dụng tìm kiếm nhị phân.

- Mỗi lần xét loại bỏ khoảng một nửa đoạn tìm kiếm.
- Số lần xét tăng theo logarit của số lượng phần tử.

Độ phức tạp thời gian:

**O(log n)**

Độ phức tạp bộ nhớ phụ:

**O(1)** vì chỉ sử dụng một số biến như `lo`, `hi`, `mid`, `count`, không tạo danh sách phụ.

### 5.3. Độ phức tạp của thêm sản phẩm

Hàm `add_item()` gồm các bước:

1. Kiểm tra mã và tên: O(1) vì độ dài mã và tên bị giới hạn.
2. Gọi `insert_position()` để tìm vị trí chèn bằng tìm kiếm nhị phân: O(log n).
3. Kiểm tra mã trùng tại vị trí tìm được: O(1).
4. Dùng `items.insert()` để chèn sản phẩm: O(n) trong trường hợp xấu nhất vì phải dịch chuyển các phần tử phía sau.

Tổng độ phức tạp:

`O(log n) + O(n) = O(n)`

**Kết luận:**

| Chức năng | Độ phức tạp thời gian |
|---|---|
| Xem kho | O(n) |
| Tra mã sản phẩm | O(log n) |
| Tìm vị trí chèn | O(log n) |
| Chèn sản phẩm vào list | O(n) |
| Thêm sản phẩm tổng thể | O(n) |

Tìm kiếm nhị phân giúp tra cứu nhanh trên danh sách lớn. Tuy nhiên, thao tác thêm vẫn có độ phức tạp O(n) do đặc điểm dịch chuyển phần tử của list trong Python.