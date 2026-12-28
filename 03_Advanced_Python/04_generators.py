def count_up_to(limit):
    """Yield numbers from 1 through limit."""
    number = 1
    while number <= limit:
        yield number
        number += 1


def make_batches(items, batch_size):
    """Yield list batches without building every batch at once."""
    if batch_size <= 0:
        raise ValueError("batch_size must be greater than zero")

    for start in range(0, len(items), batch_size):
        yield items[start:start + batch_size]


def read_like_stream(lines):
    """Yield non-empty, cleaned lines one at a time."""
    for line in lines:
        cleaned = line.strip()
        if cleaned:
            yield cleaned


if __name__ == "__main__":
    print("Counting:")
    for number in count_up_to(5):
        print(number)

    print("\nBatches:")
    data = [10, 20, 30, 40, 50, 60, 70]
    for batch in make_batches(data, 3):
        print(batch)

    print("\nCleaned lines:")
    sample_lines = ["  Python  ", "", "  Generators are useful  "]
    for line in read_like_stream(sample_lines):
        print(line)

# PRACTICE TASKS:
# 1. Write a generator that yields even numbers up to a limit.

def even_numbers(limit):
    for number in range(2, limit + 1, 2):
        yield number

for num in even_numbers(10):
    print(num)
# 2. Write a generator that yields the squares of numbers from 1 to n.

def squares(n):
    for number in range(1, n + 1):
        yield number ** 2

for square in squares(5):
    print(square)
# 3. Try make_batches([1, 2, 3, 4, 5], 2). What is the final batch?

for batch in make_batches([1, 2, 3, 4, 5], 2):
    print(batch)

# 4. Try batch_size=0. Why is the ValueError helpful?
def make_batches(items, batch_size):
    if batch_size <= 0:
        raise ValueError("batch_size must be greater than zero")

    for start in range(0, len(items), batch_size):
        yield items[start:start + batch_size]
list(make_batches([1, 2, 3, 4, 5], 0))

# 5. Convert a generator to a list with list(count_up_to(5)).
result = list(count_up_to(5))

print(result)
