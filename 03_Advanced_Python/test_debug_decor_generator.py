import logging, time 
from functools import wraps

logging.basicConfig(level = logging.INFO)

def timed(func):
    @wraps(func)
    def wrapper(*args , **kwargs):
        start = time.perf_counter()
        result = func(*args , **kwargs)
        logging.info("%s took %.4fs" , func.__name__, time.perf_counter() - start)
        return result
    return wrapper

def batches(items: list, size: int):
    for i in range(0 , len(items) , size):
        yield items[i:i + size]

@timed 
def total(n: int)-> int:
    return sum(range(n))


def test_batches():
    assert list(batches([10, 20, 30, 40], 2)) == [
        [10, 20], [30, 40]
    ]

    assert list(batches([1, 2, 3], 2)) == [
        [1, 2], [3]
    ]

    assert list(batches([1, 2, 3], 1)) == [
        [1], [2], [3]
    ]

    assert list(batches([], 2)) == []

    assert list(batches([10, 20, 30], 3)) == [
        [10, 20, 30]
    ]

test_batches()
print(total(100000))