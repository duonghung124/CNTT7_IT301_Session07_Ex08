# PHÂN TÍCH – IT301 Session 07, Bài 08

## 1. Di chuyển sai chiều trong `prev_song()`

Sau `play_first()`, `current` trỏ tới node `ZM001`. Sau `next_song()`,
`current` trỏ tới node `ZM002`.

Mã `prev_song()` cũ lại thực hiện:

```python
self.current = self.current.next
```

Vì vậy, từ `ZM002` nó đi theo liên kết `next` và tới `ZM003`, tức là đi
sang bài sau thay vì bài trước.

Cần sửa dòng gán thành:

```python
self.current = self.current.prev
```

## 2. Vượt quá biên danh sách

Ở lần bấm "Bài trước" thứ hai theo kịch bản lỗi, `current` đang ở `ZM003`.
Node cuối không có node kế tiếp nên `current.next` là `None`. Lệnh gán cũ
`self.current = self.current.next` làm `current` trở thành `None`.

Dòng `return "Đang phát: " + self.current.value` sau đó truy cập `.value`
trên `None`, gây `AttributeError: 'NoneType' object has no attribute
'value'`.

Sau lỗi này, `Player.current` vẫn là `None`; trình phát không còn biết node
nào là bài đang phát. Vì vậy phải kiểm tra biên trước khi gán con trỏ. Nếu
kiểm tra sau khi gán thì trạng thái hợp lệ đã bị mất và không thể trả về bài
đang phát một cách an toàn.

## 3. Điều kiện nhận biết hai biên bằng `current`

- Đang ở bài cuối: `self.current.next is None`.
- Đang ở bài đầu: `self.current.prev is None`.

Các điều kiện này chỉ dùng node hiện tại và các liên kết của nó, không cần
truy cập `head` hoặc `tail`.

## 4. Trường hợp chưa phát bài nào hoặc danh sách rỗng

Với trình phát mới mở, `current` là `None`. `next_song()` cũ thực hiện
`self.current = self.current.next`; biểu thức `self.current.next` gây
`AttributeError: 'NoneType' object has no attribute 'next'` ngay tại dòng
gán này.

`play_first()` cũ gán `self.current = self.head`. Nếu danh sách rỗng thì
`head` là `None`, nên `current` cũng là `None`; dòng return truy cập
`self.current.value` và gây `AttributeError`.

Cách sửa là kiểm tra `self.current is None` ở đầu `next_song()` và
`prev_song()`, trả về `Chưa phát bài nào.`. Trong `play_first()`, kiểm tra
`self.head is None` trước khi truy cập `.value`; khi rỗng trả về
`Danh sách phát đang trống.`.

## 5. Độ phức tạp

Với danh sách liên kết đôi, mỗi lần bấm nút chỉ kiểm tra một liên kết và có
thể di chuyển `current` sang node kề bên. Vì vậy `next_song()` và
`prev_song()` đều tốn **O(1)** thời gian, không phụ thuộc danh sách có 3 hay
3.000 bài. `play_first()` cũng tốn **O(1)** vì chỉ gán `current = head`.

Nếu dùng danh sách liên kết đơn, mỗi node chỉ có `next`, không có `prev`.
Muốn tìm node đứng trước `current`, phải bắt đầu từ `head` và duyệt lần lượt
để tìm node có `next` trỏ tới `current`. Trong trường hợp xấu nhất phải đi
qua gần như toàn bộ n node, nên thao tác "Bài trước" tốn **O(n)**.
