# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không cần nhập thêm | In toàn bộ sản phẩm theo thứ tự giá, mã và tổng số sản phẩm | Danh mục rỗng: `Có 0 sản phẩm` |
| 2.1. Lọc trong khoảng | Giá từ, giá đến (chuỗi, chuyển thành int) | In sản phẩm có giá từ `low` đến `high`, bao gồm cả hai đầu | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`; khoảng ngược: `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`; khoảng rỗng: `Có 0 sản phẩm` |
| 2.2. Lọc dưới mức giá | Giá (chuỗi, chuyển thành int) | In sản phẩm có giá nhỏ hơn giá nhập | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`; không có sản phẩm: `Có 0 sản phẩm` |
| 2.3. Lọc từ mức giá trở lên | Giá (chuỗi, chuyển thành int) | In sản phẩm có giá lớn hơn hoặc bằng giá nhập | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`; không có sản phẩm: `Có 0 sản phẩm` |
| 2.4. Quay lại | Lựa chọn 4 | Quay về menu chính | Lựa chọn khác 1-4: `Lỗi: Lựa chọn lọc phải từ 1 đến 4` |
| 3. Gợi ý theo ngân sách | Ngân sách (chuỗi, chuyển thành int) | In sản phẩm đắt nhất không vượt ngân sách và sản phẩm rẻ nhất vượt ngân sách | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`; không có sản phẩm phù hợp: in `không có` |
| 4. Thêm sản phẩm | Giá, mã sản phẩm, tên sản phẩm | Thêm sản phẩm đúng vị trí và in `Đã thêm <mã> ở vị trí <i>` | Giá sai: `Giá phải là số nguyên từ 0 đến 200000000`; mã sai: `Mã sản phẩm phải có dạng NK và 4 chữ số`; mã trùng: `Mã sản phẩm đã có: <mã>`; tên sai: `Tên sản phẩm phải có từ 1 đến 40 ký tự` |
| 5. Thoát | Lựa chọn 5 | In số lượng sản phẩm hiện tại và thông báo tạm biệt | Không có |

## 2. Luồng chương trình và menu phụ

### Menu chính

1. Khởi tạo danh mục bằng `make_catalog()`.
2. Tạo tập `codes` chứa các mã sản phẩm hiện có.
3. Hiển thị menu chính.
4. Nhận lựa chọn từ người dùng.
5. Xử lý theo lựa chọn:
   - Chọn 1: Hiển thị toàn bộ danh mục.
   - Chọn 2: Gọi menu phụ lọc giá.
   - Chọn 3: Kiểm tra ngân sách, gọi `suggest()` và in hai gợi ý.
   - Chọn 4: Nhập thông tin sản phẩm, kiểm tra dữ liệu và gọi `add_product()`.
   - Chọn 5: In thông báo thoát và kết thúc chương trình.
   - Lựa chọn khác: In thông báo lựa chọn không hợp lệ.
6. Nếu phát sinh `ValueError`, in `Lỗi: <thông báo>` và tiếp tục vòng lặp menu.

### Menu phụ lọc giá

1. Hiển thị bốn lựa chọn:
   - 1: Trong khoảng giá.
   - 2: Dưới mức giá.
   - 3: Từ mức giá trở lên.
   - 4: Quay lại.
2. Nếu chọn 1, nhập giá từ và giá đến, kiểm tra dữ liệu rồi gọi `in_range()`.
3. Nếu chọn 2, nhập giá rồi gọi `below()`.
4. Nếu chọn 3, nhập giá rồi gọi `at_least()`.
5. Nếu chọn 4, quay về menu chính.
6. Nếu nhập lựa chọn khác, báo lỗi `Lựa chọn lọc phải từ 1 đến 4`.
7. Khi có lỗi dữ liệu, in thông báo lỗi và tiếp tục menu phụ.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

Danh mục được sắp xếp theo tuple:

`(giá, mã, tên)`

Có thể sử dụng `bisect_left()` để tìm vị trí đầu tiên có giá lớn hơn hoặc bằng một mức giá.

Khi tìm theo giá, sử dụng tuple `(giá_cần_tìm,)`.

Vì Python so sánh tuple theo thứ tự từng phần tử:
- Nếu hai tuple có cùng giá, tuple ngắn hơn đứng trước tuple dài hơn.
- Do đó `(3990000,)` đứng trước `(3990000, "NK1002", "Máy lọc không khí")`.
- Điều này giúp tìm đúng sản phẩm đầu tiên có giá bằng mức cần tìm.

Bảng vị trí tìm kiếm:

| Mốc tìm | Tuple tìm kiếm | Vị trí `bisect_left` | Ý nghĩa |
|---|---|---:|---|
| 3.990.000 | `(3990000,)` | 1 | Vị trí đầu tiên có giá >= 3.990.000 |
| 4.000.000 | `(4000000,)` | 3 | Vị trí đầu tiên có giá >= 4.000.000 |
| 8.990.000 | `(8990000,)` | 4 | Vị trí đầu tiên có giá >= 8.990.000 |
| 9.000.000 | `(9000000,)` | 6 | Vị trí đầu tiên có giá >= 9.000.000 |

Các vị trí trên sử dụng chỉ số bắt đầu từ 0.

### Áp dụng cho từng truy vấn

**Lọc trong khoảng [low, high]:**

- `start = bisect_left(catalog, (low,))`
- `end = bisect_left(catalog, (high + 1,))`
- Kết quả: `catalog[start:end]`

**Lọc dưới mức giá:**

- `end = bisect_left(catalog, (price,))`
- Kết quả: `catalog[:end]`

**Lọc từ mức giá trở lên:**

- `start = bisect_left(catalog, (price,))`
- Kết quả: `catalog[start:]`

**Gợi ý theo ngân sách:**

- `pos = bisect_left(catalog, (budget + 1,))`
- Sản phẩm vừa túi tiền nhất: `catalog[pos - 1]` nếu `pos > 0`.
- Sản phẩm rẻ nhất vượt ngân sách: `catalog[pos]` nếu `pos < len(catalog)`.

## 4. Mốc "giá đến + 1"

Khi lọc trong khoảng giá, cần lấy cả sản phẩm có giá đúng bằng giá đến.

Ta sử dụng:

`bisect_left(catalog, (high + 1,))`

Vì giá sản phẩm là số nguyên nên không có giá trị nguyên nào nằm giữa `high` và `high + 1`.

Do đó, vị trí tìm được chính là vị trí đầu tiên có giá lớn hơn `high`.

Nếu dùng:

`bisect_right(catalog, (high,))`

thì có thể sai vì tuple `(high,)` đứng trước các tuple sản phẩm có cùng giá do tuple ngắn hơn được xếp trước tuple dài hơn.

`bisect_right()` sẽ trả vị trí ngay sau tuple `(high,)`, nhưng vẫn có thể đứng trước các sản phẩm có giá bằng `high`. Vì vậy các sản phẩm đúng bằng giá đến có thể bị bỏ sót.

Dùng `bisect_left(catalog, (high + 1,))` giúp lấy đầy đủ sản phẩm ở cả hai đầu khoảng.

## 5. Big-O

Gọi `n` là số sản phẩm trong danh mục và `k` là số sản phẩm được trả về.

| Thao tác | Độ phức tạp | Giải thích |
|---|---|---|
| Tìm vị trí bằng `bisect_left` | O(log n) | Tìm kiếm nhị phân trên danh mục đã sắp xếp |
| Lọc trong khoảng | O(log n + k) | Tìm hai vị trí biên và cắt danh sách |
| Lọc dưới mức giá | O(log n + k) | Tìm vị trí kết thúc và cắt danh sách |
| Lọc từ mức giá trở lên | O(log n + k) | Tìm vị trí bắt đầu và cắt danh sách |
| Gợi ý theo ngân sách | O(log n) | Tìm vị trí và lấy tối đa hai sản phẩm |
| Kiểm tra mã trong set | O(1) trung bình | Tra cứu mã sản phẩm bằng tập hợp |
| Tìm vị trí thêm sản phẩm | O(log n) | Dùng tìm kiếm nhị phân |
| Chèn sản phẩm | O(n) | Các phần tử phía sau phải dịch chuyển |
| Cập nhật set mã | O(1) trung bình | Thêm mã vào tập hợp |

Tổng kết:

- Các truy vấn sử dụng tìm kiếm nhị phân, không duyệt toàn bộ danh mục.
- Lọc danh sách có thêm chi phí O(k) để tạo danh sách kết quả.
- Gợi ý ngân sách có độ phức tạp O(log n).
- Thêm sản phẩm có độ phức tạp O(n) do thao tác chèn vào list.
- Bộ nhớ phụ cho danh sách kết quả là O(k).

Nhờ danh mục luôn được sắp xếp theo `(giá, mã)`, các thao tác tìm kiếm có thể thực hiện hiệu quả ngay cả khi danh mục có 100.000 sản phẩm.