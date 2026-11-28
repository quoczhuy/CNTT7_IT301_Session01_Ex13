# Phân tích và thiết kế: kiểm tra mã vận đơn trùng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `has_duplicate_v1(codes)` | `codes`: `list[str]` (danh sách các chuỗi mã vận đơn; không bị sửa đổi) | `bool`: `True` nếu có ít nhất hai mã trùng nhau sau khi chuẩn hóa (`strip().upper()`), ngược lại `False` | - Bẫy 1 (khác hoa/thường, thừa khoảng trắng): `True`<br>- Bẫy 2 (trùng ở hai đầu): `True`<br>- Bẫy 3 (không sửa `codes`): giữ nguyên danh sách đầu vào<br>- Bẫy 4 (`[]` hoặc 1 phần tử): `False`<br>- Bẫy 5 (100.000 phần tử): vẫn trả về `False` nhưng quá chậm ($\sim 225$ giây, vượt giới hạn 3 giây) |
| `has_duplicate_v2(codes)` | `codes`: `list[str]` (danh sách các chuỗi mã vận đơn; không bị sửa đổi) | `bool`: `True` nếu có ít nhất hai mã trùng nhau sau khi chuẩn hóa (`strip().upper()`), ngược lại `False` | - Bẫy 1: `True`<br>- Bẫy 2: `True`<br>- Bẫy 3: giữ nguyên danh sách `codes` đầu vào<br>- Bẫy 4 (`[]` hoặc 1 phần tử): `False`<br>- Bẫy 5 (100.000 phần tử không trùng): trả về `False` trong khoảng $0{,}0075$ giây ($\ll 3$ giây) |
| `print_check_message(codes)` | `codes`: `list[str]` (danh sách các chuỗi mã vận đơn; không bị sửa đổi) | `str`:<br>- `"Không có mã trùng, in <n> vận đơn."` nếu không trùng<br>- `"Phát hiện mã vận đơn trùng, dừng in."` nếu có mã trùng | - Bẫy 1, Bẫy 2: `"Phát hiện mã vận đơn trùng, dừng in."`<br>- Bẫy 3: giữ nguyên `codes` để máy in sử dụng<br>- Bẫy 4: `"Chưa có vận đơn để in."` nếu `codes` rỗng; `"Không có mã trùng, in 1 vận đơn."` nếu có 1 phần tử<br>- Bẫy 5 (100.000 phần tử): `"Không có mã trùng, in 100000 vận đơn."` trong $\approx 0{,}0075$ giây ($< 3$ giây) |

## 2. Giải pháp 1

Ý tưởng:
Sử dụng hai vòng lặp lồng nhau để duyệt tất cả các cặp chỉ số `(i, j)` với `0 <= i < j < n`. Ở mỗi cặp, chuẩn hóa hai mã bằng `normalize_code()` rồi so sánh trực tiếp với nhau mà không tạo bản sao danh sách mới và không làm thay đổi danh sách gốc. Nếu phát hiện một cặp bằng nhau thì trả về `True` ngay; duyệt hết tất cả cặp mà không có cặp nào trùng thì trả về `False`.

Minh họa trên ví dụ ở mục 1:
Xét lô minh họa từ mục 1: `["SPX0001", " spx0002", "SPX0003", "SPX0002 "]` (trong đó `" spx0002"` và `"SPX0002 "` là hai mã nhập tay cùng biểu diễn `SPX0002`):
- `i = 0` (`"SPX0001"`): lần lượt so với `j = 1` (`"SPX0002"`), `j = 2` (`"SPX0003"`), `j = 3` (`"SPX0002"`) → đều khác nhau.
- `i = 1` (`"SPX0002"`): so với `j = 2` (`"SPX0003"`) → khác nhau; so với `j = 3` (`"SPX0002"`) → bằng nhau → dừng và trả về `True`.

Mã giả:
```text
HÀM has_duplicate_v1(codes):
    n <- độ dài(codes)
    VỚI i TỪ 0 ĐẾN n - 1:
        code_i <- normalize_code(codes[i])
        VỚI j TỪ i + 1 ĐẾN n - 1:
            NẾU code_i == normalize_code(codes[j]):
                TRẢ VỀ True
    TRẢ VỀ False
```

## 3. Giải pháp 2

Ý tưởng:
Tạo một danh sách mới chứa toàn bộ các mã đã được chuẩn hóa bằng `normalize_code()`, sau đó sắp xếp danh sách bản sao này theo thứ tự tăng dần (`sorted()`). Khi danh sách đã được sắp xếp, mọi mã trùng nhau (nếu có) chắc chắn sẽ đứng ngay cạnh nhau, nên chỉ cần duyệt một lượt từ đầu đến phần tử kế cuối để kiểm tra các cặp kề nhau. Cách làm này không dùng `set`/`dict` và giữ nguyên hoàn toàn danh sách `codes` ban đầu.

Minh họa trên ví dụ ở mục 1:
Xét lô minh họa từ mục 1: `["SPX0001", " spx0002", "SPX0003", "SPX0002 "]`:
- Bước 1 (Chuẩn hóa vào bản sao): `["SPX0001", "SPX0002", "SPX0003", "SPX0002"]`.
- Bước 2 (Sắp xếp tăng dần): `["SPX0001", "SPX0002", "SPX0002", "SPX0003"]`.
- Bước 3 (Kiểm tra cặp kề nhau):
  - `index = 0`: `"SPX0001" == "SPX0002"` → Sai.
  - `index = 1`: `"SPX0002" == "SPX0002"` → Đúng → dừng và trả về `True`.

Mã giả:
```text
HÀM has_duplicate_v2(codes):
    sorted_codes <- SẮP_XẾP([normalize_code(code) VỚI MỖI code TRONG codes])
    VỚI index TỪ 0 ĐẾN độ dài(sorted_codes) - 2:
        NẾU sorted_codes[index] == sorted_codes[index + 1]:
            TRẢ VỀ True
    TRẢ VỀ False
```

## 4. Đo thời gian bằng timeit

Đo trên trường hợp xấu nhất (tất cả `n` mã đều khác nhau, dạng `SPX000000` ... `SPX{n-1:06d}`):

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---|---|---|
| 1.000 | 0.024927 | 0.000076 |
| 2.000 | 0.096535 | 0.000159 |
| 4.000 | 0.363708 | 0.000283 |

Phiên bản Python và máy đo:
- Phiên bản Python: `Python 3.14.6`
- Máy đo: `Apple M3 Pro`, `macOS 26.7.3` (Build `25G342`)

*(Bổ sung kiểm chứng bẫy 5: với `n = 100.000` mã không trùng, `print_check_message` dùng Giải pháp 2 chạy trong `0.007535` giây.)*

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ | $O(n \log n)$ |
| Bộ nhớ phụ (Big-O) | $O(1)$ | $O(n)$ |
| Kết quả đo | Tăng gấp ~4 lần khi `n` tăng gấp đôi (`0.0249s` → `0.0965s` → `0.3637s`) | Tăng gần tuyến tính theo $n \log n$ (`0.000076s` → `0.000159s` → `0.000283s`), nhanh hơn $> 1.280$ lần ở $n = 4.000$ |
| Dễ đọc, dễ bảo trì | Rất dễ hiểu, trực quan (hai vòng lặp lồng nhau) | Rất gọn gàng, dễ đọc nhờ hàm `sorted()` chuẩn của Python |
| Phù hợp với bối cảnh | Không phù hợp: với $n = 100.000$, $O(n^2)$ mất hàng trăm giây, vi phạm giới hạn 3 giây của máy in | Rất phù hợp: không dùng `set`/`dict`, giữ nguyên thứ tự `codes` gốc, xử lý $100.000$ vận đơn chỉ trong ~0,0075 giây |

Giải pháp được chọn và lý do:
Chọn **Giải pháp 2 (`has_duplicate_v2`)** cho hàm `print_check_message(codes)`. Lý do: từ bảng so sánh, Giải pháp 1 có độ phức tạp $O(n^2)$ nên thời gian chạy tăng theo bình phương kích thước dữ liệu (tới `0.3637` giây ngay ở $n = 4.000$, suy ra với $n = 100.000$ sẽ mất hơn $220$ giây), không thể đáp ứng yêu cầu dưới $3$ giây trước khi in. Ngược lại, Giải pháp 2 có độ phức tạp $O(n \log n)$, chỉ tốn bộ nhớ phụ $O(n)$ chấp nhận được cho $100.000$ chuỗi ngắn, giữ nguyên danh sách gốc và thực thi chỉ mất $0.007535$ giây cho $100.000$ vận đơn — vượt xa yêu cầu dưới $3$ giây, đồng thời mã nguồn gọn và dễ bảo trì.

## 6. Chạy tay

Chạy tay trên lô ở bẫy 2: `codes = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]`.

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | `total_codes = 4`, `first_index = 0`, `first_code = "SPX0009"`. | Chuẩn hóa từng phần tử vào bản sao: `["SPX0009", "SPX0001", "SPX0002", "SPX0009"]`. |
| 2 | `second_index = 1`: so sánh `"SPX0009"` với `"SPX0001"` (lần 1) → khác nhau. | Sắp xếp bản sao bằng `sorted()` (Timsort thực hiện 8 phép so sánh phần tử) → `sorted_codes = ["SPX0001", "SPX0002", "SPX0009", "SPX0009"]`. |
| 3 | `second_index = 2`: so sánh `"SPX0009"` với `"SPX0002"` (lần 2) → khác nhau. | Duyệt `index = 0`: so sánh `sorted_codes[0]` (`"SPX0001"`) với `sorted_codes[1]` (`"SPX0002"`) (lần 1 sau sắp xếp) → khác nhau. |
| 4 | `second_index = 3`: so sánh `"SPX0009"` với `"SPX0009"` (lần 3) → bằng nhau, trả về `True` và dừng. | Duyệt `index = 1`: so sánh `sorted_codes[1]` (`"SPX0002"`) với `sorted_codes[2]` (`"SPX0009"`) (lần 2 sau sắp xếp) → khác nhau. |
| 5 | — | Duyệt `index = 2`: so sánh `sorted_codes[2]` (`"SPX0009"`) với `sorted_codes[3]` (`"SPX0009"`) (lần 3 sau sắp xếp) → bằng nhau, trả về `True` và dừng. |

Số lần so sánh hai mã: giải pháp 1 là **3** lần; giải pháp 2 là **3** lần ở bước duyệt cặp kề nhau sau khi sắp xếp (cộng thêm **8** lần so sánh trong quá trình `sorted()` sắp xếp 4 phần tử, tổng cộng **11** lần).
