import time
import pytest
from hang_cho_vong import KitchenQueue


def test_invalid_capacity():
    for bad in (0, -3, 2.5, "10", None, True, False):
        with pytest.raises(ValueError, match="Sức chứa phải là số nguyên dương"):
            KitchenQueue(bad)


def test_empty_and_full_trap1():
    q = KitchenQueue(2)
    assert q.dequeue() is None
    assert q.peek() is None
    assert q.size() == 0
    assert q.is_full() is False

    assert q.enqueue("GF1") is True
    assert q.enqueue("GF2") is True
    assert q.is_full() is True
    assert q.enqueue("GF3") is False
    assert q.to_list() == ["GF1", "GF2"]


def test_wrap_around_trap2():
    q = KitchenQueue(3)
    assert [q.enqueue(f"GF{i}") for i in range(1, 4)] == [True, True, True]
    assert q.dequeue() == "GF1"
    assert q.dequeue() == "GF2"
    assert q.enqueue("GF4") is True
    assert q.enqueue("GF5") is True
    assert q.is_full() is True
    assert q._data == ["GF4", "GF5", "GF3"]
    assert q.to_list() == ["GF3", "GF4", "GF5"]


def test_single_slot_queue_trap3():
    q = KitchenQueue(1)
    for i in range(10):
        code = f"ORDER_{i}"
        assert q.enqueue(code) is True
        assert q.is_full() is True
        assert q.peek() == code
        assert q.enqueue("EXTRA") is False
        assert q.dequeue() == code
        assert q.size() == 0
        assert q.peek() is None


def test_no_lingering_references_trap4():
    q = KitchenQueue(3)
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")
    assert q.dequeue() == "A"
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.dequeue() is None
    assert q._data == [None, None, None]


def test_no_resize_and_performance_trap5():
    q = KitchenQueue(50)
    start = time.perf_counter()
    for i in range(200_000):
        if q.is_full():
            q.dequeue()
        assert q.enqueue(f"GF{i}") is True
    elapsed = time.perf_counter() - start
    assert len(q._data) == 50
    assert q.size() == 50
    assert elapsed < 1.0


def test_sample_scenario_exact_output():
    q = KitchenQueue(3)
    assert [q.enqueue(f"GF{i}") for i in range(1, 5)] == [True, True, True, False]
    assert q.dequeue() == "GF1"
    assert q.peek() == "GF2"
    assert q.to_list() == ["GF2", "GF3"]
    assert q.enqueue("GF5") is True
    assert q.to_list() == ["GF2", "GF3", "GF5"]
    assert q.is_full() is True
    assert [q.dequeue() for _ in range(4)] == ["GF2", "GF3", "GF5", None]
    assert q.size() == 0


def test_peek_does_not_mutate_queue():
    q = KitchenQueue(4)
    q.enqueue("X")
    q.enqueue("Y")
    assert q.peek() == "X"
    assert q.peek() == "X"
    assert q.size() == 2
    assert q.to_list() == ["X", "Y"]
