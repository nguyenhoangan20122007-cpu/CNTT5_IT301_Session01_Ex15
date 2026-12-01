# Phản biện mã AI cho báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

Dự đoán kết quả trước khi gọi mã AI. Sau khi sửa, chạy lại cùng dữ liệu trên cả hai hàm và kiểm tra list đầu vào giữ nguyên. Dòng 8 ghi tóm tắt vì chương trình đã so sánh đủ 25.000 mã với danh sách mong đợi.

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `['KH01']`, ngưỡng 1 | `['KH01']` | `[]` | Sai | Cả hai trả `['KH01']` |
| 2 | `[' kh03 ', ' kh03 ']`, ngưỡng 1 | `['KH03']` | `[' kh03 ']` | Sai | Cả hai trả `['KH03']` |
| 3 | `['KH09', 'KH02', 'KH09', 'KH02']`, ngưỡng 1 | `['KH02', 'KH09']` | `['KH09', 'KH02']` | Sai | Cả hai trả `['KH02', 'KH09']` |
| 4 | `['KH03', ' kh03 ', 'kh03']`, ngưỡng 2 | `['KH03']` | `[]` | Sai | Cả hai trả `['KH03']` |
| 5 | `['kh09 ', 'KH02', ' KH02', 'KH09', 'kh09', 'KH07']`, ngưỡng 2 | `['KH02', 'KH09']` | `[]` | Sai | Cả hai trả `['KH02', 'KH09']` |
| 6 | `['KH04', 'KH05', 'KH05']`, ngưỡng 3 | `[]` | `[]` | Đúng | Cả hai trả `[]` |
| 7 | `[]`, ngưỡng 2 | `[]` | `[]` | Đúng | Cả hai trả `[]` |
| 8 | Hai lượt mã từ `KH25000` xuống `KH00001`, ngưỡng 2 | 25.000 mã từ `KH00001` đến `KH25000` | `[]` | Sai | Cả hai trả đủ 25.000 mã theo thứ tự tăng dần |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| Bỏ sót khách có đúng ngưỡng | 1 và 8 | `buyers.count(b) > min_orders` | Phép `>` chỉ chấp nhận số đơn lớn hơn ngưỡng. Quy tắc nghiệp vụ yêu cầu `>=`. |
| Thiếu chuẩn hóa mã | 2, 4 và 5 | `buyers.count(b)` và `result.append(b)` | Đếm chuỗi gốc tách các cách viết khác nhau của cùng một mã. Khi thêm kết quả, chữ thường và khoảng trắng vẫn còn. |
| Trả sai thứ tự mã | 3 | `for b in buyers`, `result.append(b)`, `return result` | Kết quả giữ thứ tự khách xuất hiện lần đầu. Không có bước đưa các mã về thứ tự tăng dần. |

### Chạy tay lỗi ngưỡng

Bộ 1 chỉ có một đơn và ngưỡng bằng 1.

| Lượt | `b` | `buyers.count(b)` | `count > 1` | `result` sau lượt |
|---|---|---|---|---|
| 1 | `KH01` | 1 | Sai | `[]` |

`KH01` có đúng một đơn nên phải được đưa vào kết quả.

### Chạy tay lỗi chuẩn hóa

Ở bộ 2, hai đơn cùng có mã gốc `" kh03 "`. Đây là bộ nhỏ nhất cho thấy mã trả về chưa chuẩn hóa khi ngưỡng dương và điều kiện `>` vẫn đúng.

| Lượt | `b` | Số đơn theo mã gốc | `b not in result` | `result` sau lượt |
|---|---|---|---|---|
| 1 | `" kh03 "` | 2 | Đúng | `[" kh03 "]` |
| 2 | `" kh03 "` | 2 | Sai | `[" kh03 "]` |

Bộ 4 cho thấy việc đếm bằng chuỗi gốc cũng có thể làm mất khách khỏi kết quả. Ngưỡng là 2 và mã sau chuẩn hóa có 3 đơn.

| Lượt | `b` | Số đơn theo mã gốc | `count > 2` | `result` sau lượt |
|---|---|---|---|---|
| 1 | `"KH03"` | 1 | Sai | `[]` |
| 2 | `" kh03 "` | 1 | Sai | `[]` |
| 3 | `"kh03"` | 1 | Sai | `[]` |

Cả ba mã đều phải được chuẩn hóa thành `KH03` trước khi đếm.

### Chạy tay lỗi thứ tự

Bộ 3 dùng ngưỡng 1 và mỗi khách có hai đơn. Với ngưỡng dương và điều kiện cũ `>`, cần ít nhất bốn đơn để hai khách cùng lọt vào kết quả và làm lộ lỗi thứ tự.

| Lượt | `b` | Số đơn | `b not in result` | `result` sau lượt |
|---|---|---|---|---|
| 1 | `KH09` | 2 | Đúng | `['KH09']` |
| 2 | `KH02` | 2 | Đúng | `['KH09', 'KH02']` |
| 3 | `KH09` | 2 | Sai | `['KH09', 'KH02']` |
| 4 | `KH02` | 2 | Sai | `['KH09', 'KH02']` |

Thứ tự tăng dần theo mã là `['KH02', 'KH09']`.

## 3. Độ phức tạp thật của mã AI

Với n đơn của n khách khác nhau, vòng lặp gọi `buyers.count(b)` n lần. Mỗi lần `count()` phải xét đủ n vị trí để đếm mọi lần xuất hiện của mã đó. Tổng cộng là n × n = n² lượt xét phần tử để so khớp.

Nếu `min_orders >= 1`, với n khách khác nhau thì `count(b)` luôn bằng 1. Điều kiện trước `and` sai nên `b not in result` thực hiện 0 lượt so sánh. Nếu `min_orders = 0`, mọi mã khác nhau đều qua điều kiện đếm. Khi đó `b not in result` phải quét danh sách dài lần lượt 0, 1, …, n − 1, tổng cộng n(n − 1)/2 lượt so sánh.

Thời gian của mã AI là Θ(n²) khi coi chi phí so sánh mã là hằng số. Nếu không tính list kết quả vào bộ nhớ phụ, mã gốc dùng O(1) bộ nhớ phụ. Nếu tính cả kết quả, list `result` chiếm O(r) với r là số khách được trả về, tối đa O(n).

Với bộ 8, mã gốc mất **36,491007 giây** và trả 0 mã dù cả 25.000 khách đều đủ ngưỡng. Đo một lần cho mỗi phiên bản bằng `time.perf_counter()` trên cùng môi trường Codex Cloud, Python 3.12.14, Linux x86_64, CPU AMD EPYC 9V74. Thời gian chỉ tính lời gọi hàm, không tính tạo dữ liệu, in kết quả hoặc đối chiếu.

## 4. Nhật ký giữ, sửa, loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Duyệt theo nhóm mã đã chuẩn hóa và sắp xếp. Mỗi mã khác nhau được xử lý một lần. |
| `buyers.count(b) > min_orders` | Sửa | Giữ `count()` trong hàm thứ nhất, đếm trên bản sao đã chuẩn hóa và dùng `>=` để tính cả khách đúng ngưỡng. |
| `b not in result` và `result.append(b)` | Loại bỏ kiểm tra `in`, giữ `append` | Mỗi nhóm chỉ sinh một mã nên không cần quét lại `result`. Thêm mã chuẩn nếu nhóm đủ đơn. |
| Giá trị trả về `result` | Giữ | Đầu ra vẫn là một list mã khách và nay tăng dần theo mã. |
| Lời giải thích về độ phức tạp | Sửa | `count()` quét toàn bộ list. Hàm dùng `count()` có thời gian O(n²) trong trường hợp xấu nhất, còn bản nhóm liên tiếp là O(n log n). |

## 5. Giải pháp thứ hai

Tạo một list mới gồm các mã đã bỏ khoảng trắng và chuyển thành chữ hoa, rồi sắp xếp tăng dần. Những đơn của cùng một khách nằm cạnh nhau, nên chỉ cần duyệt một lần qua các nhóm liên tiếp để đếm. Hai hàm cùng dùng bản sao đã chuẩn hóa. Bản nhanh đếm số phần tử của từng nhóm, còn bản thứ nhất dùng `count()` trên cả list cho từng mã khác nhau.

Mã giả của bản nhanh

```text
mã đã xếp ← sắp xếp bản sao chứa các mã đã chuẩn hóa
kết quả ← list rỗng
với mỗi nhóm mã bằng nhau liên tiếp trong mã đã xếp
    số đơn ← đếm các phần tử trong nhóm
    nếu số đơn >= min_orders
        thêm mã của nhóm vào kết quả
trả về kết quả
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n log n + nk) với k mã khác nhau, xấu nhất O(n²). | O(n log n) để sắp xếp, sau đó O(n) để đếm. |
| Bộ nhớ phụ (Big-O) | O(n) cho bản sao đã chuẩn hóa và vùng nhớ khi sắp xếp. | O(n) cho bản sao đã chuẩn hóa và vùng nhớ khi sắp xếp. |
| Thời gian đo với 50.000 đơn | 12,454727 giây. | 0,015696 giây. |
| Dễ đọc | `count()` diễn đạt trực tiếp cách đếm đơn của một mã. | Cần hiểu cách gom các mã liền nhau. Tách được rõ bước sắp xếp và bước đếm. |
| Phù hợp với 100 đơn / 50.000 đơn | Đủ dùng với 100 đơn. Quét lại quá nhiều lần nếu có 50.000 đơn của nhiều khách. | Phù hợp cả hai quy mô. Đặc biệt có lợi với 50.000 đơn vì chỉ duyệt nhóm một lần sau khi sắp xếp. |

Chọn `loyal_customers_fast` cho báo cáo quý. Cả hai hàm cho đúng kết quả ở 8 bộ thử và giữ nguyên list đầu vào. Bản nhanh hoàn thành bộ 50.000 đơn trong khoảng 0,016 giây, dùng sắp xếp và gom nhóm liên tiếp mà không cần bảng băm.

Chạy lại bảy bộ nhỏ bằng `python than_thiet.py`. Thêm `--benchmark` để chạy cả bộ 50.000 đơn và đo thời gian hai hàm. Tệp `kiem_tra.py` gốc vẫn đạt 3/3 mục.
