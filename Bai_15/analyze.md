# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders)                                              | Kết quả đúng             | Kết quả của mã AI       | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|   
| 1 |(["KH01", "KH02", "KH01", "KH03", "KH01"], 2)                               |["KH01"]                  |["KH01"]                 |Đúng        |["KH01"] / ["KH01"] |
| 2 |(["KH01", "KH02", "KH01", "KH02"], 2)                                       |["KH01", "KH02"]          |[]                       |Sai         |["KH01", "KH02"] / ["KH01", "KH02"] |
| 3 |(["KH03", "KH01", "KH03", "KH02", "KH01", "KH02"], 1)                       |["KH01", "KH02", "KH03"]  |["KH03", "KH01", "KH02"] |Sai         |["KH01", "KH02", "KH03"] / ["KH01", "KH02", "KH03"] |
| 4 |([], 1)                                                                     |[]                        |[]                       |Đúng        |[] / [] |
| 5 |(["KH03", "KH01", "KH02"], 1)                                               |["KH01", "KH02", "KH03"]  |[]                       |Sai         |["KH01", "KH02", "KH03"] / ["KH01", "KH02", "KH03"] |
| 6 |(["KH02", "KH01", "KH02", "KH01", "KH03", "KH02"], 2)                       |["KH01", "KH02"]          |["KH02"]                 |Sai         |["KH01", "KH02"] / ["KH01", "KH02"] |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi                               | Dòng lệnh gây lỗi                                 | Nguyên nhân |
|---|---|---|---|
| 1 |Bộ 2                                                   |buyers.count(b) > min_orders                       |Dùng > thay vì >=, khiến khách có đúng số đơn tối thiểu không được đưa vào kết quả |
| 2 |Bộ 3                                                   |return result                                      |Trả về danh sách theo thứ tự xuất hiện ban đầu, không sắp xếp tăng dần theo mã khách |
| 3 |Có thể kiểm tra bằng danh sách nhiều khách khác nhau   |Chú thích # Độ phức tạp: O(n), bộ nhớ phụ O(1).    |Nhận định độ phức tạp sai. count() và phép kiểm tra in có thể phải duyệt nhiều phần tử; danh sách result cũng cần bộ nhớ |

### Chạy tay lỗi 1
buyers = ["KH01", "KH02", "KH01", "KH02"]
min_orders = 2
Đếm số đơn:
KH01 có 2 đơn
KH02 có 2 đơn
### Chạy tay lỗi 2
buyers.count(b) > min_orders
Với KH01: 2 > 2 là False
Với KH02: 2 > 2 là False
Do đó kết quả AI trả về là []
Trong khi yêu cầu là có từ 2 đơn trở lên, nên điều kiện đúng phải là 2 >= 2. Kết quả chính xác là ["KH01", "KH02"]
### Chạy tay lỗi 3
buyers = ["KH03", "KH01", "KH03", "KH02", "KH01", "KH02"]
min_orders = 1
Đếm số đơn:
KH03 có 2 đơn
KH01 có 2 đơn
KH02 có 2 đơn
Cả ba khách đều thỏa mãn điều kiện count > 1
## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: O(n)
Số lần so sánh của `in result`: O(n^2)

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(n)

Thời gian đo với 50.000 đơn: ... giây (Python ..., máy ...)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` |Giữ ở hàm 1, thay đổi cách xử lý ở hàm 2 |Vòng lặp giúp duyệt danh sách, nhưng cách đếm bằng count() không hiệu quả |
| `buyers.count(b) > min_orders` |Sửa thành buyers.count(b) >= min_orders ở hàm 1; loại bỏ cách đếm này ở hàm 2 |Cần dùng điều kiện lớn hơn hoặc bằng và tránh đếm lặp lại nhiều lần |
| `b not in result` và `append` |Giữ ở hàm 1; thay bằng cách lọc từ dictionary ở hàm 2 |Cách này đảm bảo không thêm khách trùng, nhưng kiểm tra in trên list tốn thời gian khi danh sách lớn |
| Giá trị trả về `result` |Giữ, bổ sung result.sort() trước khi trả về |Kết quả phải là danh sách mã khách được sắp xếp tăng dần |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" |Loại bỏ và thay bằng O(n²), bộ nhớ phụ O(n) |Đây mới là độ phức tạp phù hợp với cách triển khai ban đầu |

## 5. Giải pháp thứ hai

Ý tưởng:

Mã giả:

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | | |
| Bộ nhớ phụ (Big-O) | | |
| Thời gian đo với 50.000 đơn | | |
| Dễ đọc | | |
| Phù hợp với 100 đơn / 50.000 đơn | | |

Giải pháp chọn cho báo cáo quý và lý do: