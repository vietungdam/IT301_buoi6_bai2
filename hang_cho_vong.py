"""Hàng chờ vòng (Circular Queue) dung lượng cố định cho bếp trung tâm GrabFood."""


class KitchenQueue:
    """Hàng đợi vòng dung lượng cố định, đảm bảo mọi thao tác O(1) không dồn phần tử."""

    def __init__(self, capacity):
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Sức chứa phải là số nguyên dương")
        self._capacity = capacity
        self._data = [None] * capacity
        self._head = 0
        self._size = 0

    def enqueue(self, code):
        """Thêm mã đơn vào cuối hàng chờ trong O(1); trả về False nếu hàng đã đầy."""
        if self._size == self._capacity:
            return False
        tail_index = (self._head + self._size) % self._capacity
        self._data[tail_index] = code
        self._size += 1
        return True

    def dequeue(self):
        """Lấy và xóa mã đơn đứng đầu hàng trong O(1); trả về None nếu hàng rỗng."""
        if self._size == 0:
            return None
        code = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return code

    def peek(self):
        """Xem mã đơn đứng đầu hàng mà không xóa; trả về None nếu hàng rỗng."""
        if self._size == 0:
            return None
        return self._data[self._head]

    def size(self):
        """Trả về số lượng đơn hiện đang chờ."""
        return self._size

    def is_full(self):
        """Kiểm tra hàng chờ đã đầy sức chứa hay chưa."""
        return self._size == self._capacity

    def to_list(self):
        """Trả về danh sách các mã đơn theo thứ tự từ đầu tới cuối hàng."""
        return [
            self._data[(self._head + offset) % self._capacity]
            for offset in range(self._size)
        ]


if __name__ == "__main__":
    q = KitchenQueue(3)
    print("Thêm 4 đơn:", [q.enqueue(f"GF{i}") for i in range(1, 5)])
    print("Nấu:", q.dequeue(), "| đầu hàng:", q.peek(), "| hàng:", q.to_list())
    print("Thêm GF5:", q.enqueue("GF5"), "| hàng:", q.to_list(), "| đầy:", q.is_full())
    print("Nấu hết:", [q.dequeue() for _ in range(4)], "| còn:", q.size())

    big = KitchenQueue(50)
    cooked = 0
    for i in range(200_000):
        if big.is_full():
            big.dequeue()
            cooked += 1
        big.enqueue(f"GF{i}")
    print(
        f"200.000 đơn, đã nấu: {cooked} | đang chờ: {big.size()} | đầu hàng: {big.peek()}"
    )
