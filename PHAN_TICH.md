# Phân Tích & Thiết Kế Giải Pháp — Bài 10: Hàng Chờ Đơn GrabFood (IT301)

## 1. Phân tích Input / Output cho từng hàm, phương thức

| Phương thức | Tham số đầu vào (Kiểu dữ liệu) | Giá trị trả về / Ngoại lệ (Trường hợp thường) | Xử lý trong các Edge Cases (Bẫy 1 – Bẫy 5) |
| :--- | :--- | :--- | :--- |
| `KitchenQueue(capacity)` | `capacity`: `int` (số nguyên dương $> 0$) | Khởi tạo đối tượng `KitchenQueue` với mảng cố định `capacity` ô (`None`). Nếu `capacity <= 0`, không phải `int` hoặc là `bool` $ightarrow$ ném `ValueError("Sức chứa phải là số nguyên dương")`. | **Bẫy 3 (`capacity = 1`):** Vẫn khởi tạo bình thường mảng 1 ô `[None]`. |
| `enqueue(code)` | `code`: `Any` (thường là `str`, ví dụ `"GF1"`) | Ghi `code` vào cuối hàng, tăng `_size` lên 1 và trả về `True` (`bool`). | **Bẫy 1 (Hàng đầy):** Trả về `False`, giữ nguyên `_data`, `_head`, `_size`.<br>**Bẫy 2 (Vòng đầu mảng):** Khi cuối hàng chạm cuối mảng (`_capacity - 1`) mà đầu mảng còn trống, tự quay vòng ghi vào chỉ số `0, 1, ...`. |
| `dequeue()` | Không có (`self`) | Lấy mã đơn tại `_head`, gán `None` vào ô đó, dịch `_head` sang phải 1 bước (quay vòng), giảm `_size` đi 1 và trả về `code`. | **Bẫy 1 (Hàng rỗng):** Trả về `None`, không đổi trạng thái.<br>**Bẫy 4 (Không giữ tham chiếu thừa):** Bắt buộc gán `self._data[self._head] = None` trước khi tăng `_head` để giải phóng bộ nhớ. |
| `peek()` | Không có (`self`) | Trả về mã đơn tại `_data[_head]` mà không làm thay đổi hàng. | **Bẫy 1 (Hàng rỗng):** Trả về `None`. |
| `size()` | Không có (`self`) | Trả về `int` là số lượng đơn hiện đang nằm trong hàng (`_size`). | Hàng rỗng trả `0`; hàng đầy trả `capacity`. |
| `is_full()` | Không có (`self`) | Trả về `bool`: `True` nếu `_size == _capacity`, ngược lại `False`. | **Bẫy 3 (`capacity = 1`):** Sau 1 lần `enqueue` trả `True`; sau `dequeue` trả `False`. |
| `to_list()` | Không có (`self`) | Trả về `list` chứa các mã đơn từ đầu tới cuối hàng (`_size` phần tử). | **Bẫy 2:** Duyệt theo thứ tự logic `(_head + offset) % _capacity` nên luôn trả về đúng thứ tự đơn cũ trước, đơn mới sau kể cả khi dữ liệu bị ngắt quãng qua cuối mảng. |

---

## 2. Thiết kế giải pháp (Circular Array) & Minh họa Bẫy 2

### Các thuộc tính bổ sung trong `__init__`
Để đạt độ phức tạp $O(1)$ cho cả `enqueue` và `dequeue` trên mảng tĩnh `_data = [None] * capacity` mà **không phải dồn phần tử**, ta lưu thêm 2 biến nguyên:
1. `_head` (`int`, khởi tạo `0`): Chỉ số của đơn đứng đầu hàng chờ (đơn sẽ được lấy ra tiếp theo khi gọi `dequeue()`).
2. `_size` (`int`, khởi tạo `0`): Số lượng đơn hiện đang có trong hàng. (Từ `_head` và `_size`, vị trí ghi đơn mới luôn xác định được trực tiếp mà không cần biến `_tail` riêng, tránh nhập nhằng giữa trạng thái rỗng và đầy).

### Vẽ vùng lưu trữ 3 ô (`capacity = 3`) qua từng bước của Bẫy 2

| Bước | Thao tác thực hiện | `_data[0]` | `_data[1]` | `_data[2]` | `_head` | `_size` | Kết quả `to_list()` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | Khởi tạo `KitchenQueue(3)` | `None` | `None` | `None` | `0` | `0` | `[]` |
| **1** | Thêm 3 đơn `"GF1"`, `"GF2"`, `"GF3"` (đầy) | `'GF1'` | `'GF2'` | `'GF3'` | `0` | `3` | `['GF1', 'GF2', 'GF3']` |
| **2** | Lấy đơn 1: `dequeue()` $ightarrow$ `'GF1'` | `None` | `'GF2'` | `'GF3'` | `1` | `2` | `['GF2', 'GF3']` |
| **3** | Lấy đơn 2: `dequeue()` $ightarrow$ `'GF2'` | `None` | `None` | `'GF3'` | `2` | `1` | `['GF3']` |
| **4** | Thêm đơn mới: `enqueue("GF4")` | `'GF4'` | `None` | `'GF3'` | `2` | `2` | `['GF3', 'GF4']` |
| **5** | Thêm đơn mới: `enqueue("GF5")` | `'GF4'` | `'GF5'` | `'GF3'` | `2` | `3` | `['GF3', 'GF4', 'GF5']` |

> Ở bước 4 và 5, các đơn mới `"GF4"`, `"GF5"` tái sử dụng các ô trống `0` và `1` ở đầu mảng, trong khi `to_list()` vẫn xuất đúng thứ tự `['GF3', 'GF4', 'GF5']`.

---

## 3. Công thức tính chỉ số & Cơ chế "quay về đầu vùng"

1. **Công thức tính ô ghi đơn mới (`tail_index` trong `enqueue`):**
   $$	ext{tail\_index} = (	ext{\_head} + 	ext{\_size}) mod 	ext{\_capacity}$$
2. **Công thức cập nhật ô đầu hàng sau khi lấy (`_head` trong `dequeue`):**
   $$	ext{\_head} = (	ext{\_head} + 1) mod 	ext{\_capacity}$$
3. **Giải thích cơ chế quay vòng (Wrap-around):**
   - Phép chia lấy dư `% _capacity` luôn ánh xạ mọi số nguyên không âm về tập chỉ số hợp lệ $\{0, 1, \dots, 	ext{capacity} - 1\}$.
   - Ví dụ với `capacity = 3`, khi `_head = 2` và `_size = 1` (đơn duy nhất nằm ở ô cuối cùng là chỉ số `2`), đơn mới cần ghi ở vị trí kế tiếp: $(2 + 1) mod 3 = 3 mod 3 = 0$. Chỉ số tự động "cuộn tròn" từ ô cuối `2` quay về ô đầu `0` mà không cần bất kỳ câu lệnh rẽ nhánh `if/else` nào.

---

## 4. So sánh chi phí với bản cũ (`list.pop(0)`) khi xử lý 200.000 đơn

Xét kịch bản chạy thử với `capacity = 50` và `200.000` đơn được đưa vào hệ thống:
- **Giai đoạn nạp 50 đơn đầu:** Hàng đầy `50` đơn (`0` lượt lấy).
- **Giai đoạn từ đơn thứ 51 đến đơn thứ 200.000 ($199.950$ đơn tiếp theo):** Trước mỗi lần thêm 1 đơn mới, hàng đang đầy `50` phần tử nên phải gọi `pop(0)` 1 lần. Sau khi lấy 1 đơn, trong danh sách còn lại **`49` phần tử** phải dịch chuyển sang trái 1 ô.
- **Tổng số tham chiếu phải dịch ở bản cũ (`list.pop(0)`):**
  $$199.950 	imes 49 = 9.797.550 	ext{ (gần 9,8 triệu lượt dịch tham chiếu)}$$
- **Tổng số tham chiếu phải dịch ở bản hàng chờ vòng (`KitchenQueue`):**
  $$0 	ext{ lượt dịch}$$
  Mỗi lượt `enqueue` và `dequeue` chỉ thực hiện đúng 1 phép gán và 1 phép chia lấy dư, giúp thời gian thực thi cho 200.000 lượt chỉ mất vài chục mili-giây (nhanh hơn nhiều so với giới hạn 1 giây).

---

## 5. Phương án mở rộng kích thước động (Dynamic Circular Buffer) khi `_head != 0`

Nếu sau này bếp được cấp thêm bộ nhớ và muốn nhân đôi sức chứa từ $C$ lên $2C$ khi đầy (`_size == _capacity`), ta **không được chép thẳng** `_data[0..C-1]` sang `new_data[0..C-1]` vì sẽ làm đảo lộn thứ tự các phần tử đã quay vòng (ví dụ `['GF4', 'GF5', 'GF3']` sẽ bị sai thành `'GF4'` đứng đầu).

**Cách chép đúng để bảo toàn thứ tự FIFO:**
1. Cấp phát mảng mới: `new_data = [None] * (2 * self._capacity)`.
2. Duyệt `offset` từ `0` đến `self._size - 1`, lần lượt đưa phần tử từ vị trí vòng tròn về vị trí tuyến tính bắt đầu từ `0`:
   ```python
   for offset in range(self._size):
       new_data[offset] = self._data[(self._head + offset) % self._capacity]
   ```
3. Cập nhật lại trạng thái:
   - `self._data = new_data`
   - `self._head = 0` (đơn đầu hàng được chuẩn hóa về lại ô `0`)
   - `self._capacity = 2 * self._capacity`

---

## 6. Bộ dữ liệu kiểm thử (Phủ đủ 5 bẫy ở Mục 3)

| STT | Kịch bản & Bẫy bao phủ | Dữ liệu đầu vào & Thao tác | Kết quả mong đợi (Tính tay) | Kết quả chạy thực tế | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **1** | **Khởi tạo sai tham số** | `KitchenQueue(0)`, `KitchenQueue(-5)`, `KitchenQueue(True)` | Ném `ValueError("Sức chứa phải là số nguyên dương")` | Ném đúng `ValueError("Sức chứa phải là số nguyên dương")` | Đạt |
| **2** | **Bẫy 1: Hàng đầy & rỗng** | `q = KitchenQueue(2)`: `dequeue()`, `peek()`, `enqueue("A")`, `enqueue("B")`, `enqueue("C")` | `dequeue() -> None`, `peek() -> None`, 2 lần đầu `True`, lần 3 `False`, `to_list() == ["A", "B"]` | Trả về đúng `None`, `None`, `[True, True, False]`, `['A', 'B']` | Đạt |
| **3** | **Bẫy 2: Quay vòng đầu mảng** | `q = KitchenQueue(3)`: thêm `GF1, GF2, GF3`; `dequeue()` 2 lần; thêm `GF4, GF5` | `to_list() == ["GF3", "GF4", "GF5"]`, `_data == ["GF4", "GF5", "GF3"]`, `_head == 2` | `to_list() == ['GF3', 'GF4', 'GF5']`, `_data == ['GF4', 'GF5', 'GF3']` | Đạt |
| **4** | **Bẫy 3: Hàng 1 chỗ** | `q = KitchenQueue(1)`: lặp 5 lần (`enqueue(f"D{i}")`, `is_full()`, `peek()`, `dequeue()`) | Mỗi vòng: `enqueue -> True`, `is_full -> True`, `peek -> Di`, `dequeue -> Di`, cuối cùng rỗng | Toàn bộ 5 chu kỳ thêm/lấy đều chính xác | Đạt |
| **5** | **Bẫy 4: Không giữ tham chiếu thừa** | `q = KitchenQueue(3)`: thêm `GF1, GF2, GF3`, gọi `dequeue()` 3 lần | `q._data == [None, None, None]`, `q.size() == 0` | `q._data == [None, None, None]`, `q.size() == 0` | Đạt |
| **6** | **Bẫy 5: Hiệu năng 200.000 đơn** | `big = KitchenQueue(50)`: đẩy 200.000 đơn, hàng đầy thì `dequeue()` rồi `enqueue()` | `cooked == 199950`, `size() == 50`, `peek() == "GF199950"`, thời gian $< 1	ext{s}$ | Chạy xong trong ~`0.09s`, đúng `199950`, `50`, `'GF199950'` | Đạt |

---

## 7. Phân tích độ phức tạp (Big-O)

Gọi $C = 	ext{capacity}$ là sức chứa tối đa của hàng chờ và $n = 	ext{size}()$ ($0 \le n \le C$) là số đơn hiện có:

| Thao tác / Thành phần | Độ phức tạp | Giải thích |
| :--- | :---: | :--- |
| `enqueue(code)` | $O(1)$ | Chỉ tính `(_head + _size) % _capacity` và gán trực tiếp vào mảng, không lặp, không cấp phát lại. |
| `dequeue()` | $O(1)$ | Đọc `_data[_head]`, gán `None`, cập nhật `(_head + 1) % _capacity`, không dịch phần tử. |
| `peek()` | $O(1)$ | Truy cập trực tiếp phần tử tại chỉ số `_head`. |
| `size()` | $O(1)$ | Trả về trực tiếp giá trị biến nguyên `_size`. |
| `is_full()` | $O(1)$ | So sánh trực tiếp `_size == _capacity`. |
| `to_list()` | $O(n)$ (tối đa $O(C)$) | Duyệt qua đúng $n$ đơn đang chờ để tạo danh sách kết quả theo thứ tự FIFO. |
| **Bộ nhớ phụ (Auxiliary Space)** | $O(C)$ | Mảng cố định `_data` chiếm đúng $C$ ô tham chiếu (`[None] * capacity`) cùng 2 biến nguyên `_head`, `_size` ($O(1)$). Không phát sinh cấp phát động khi vận hành. |
