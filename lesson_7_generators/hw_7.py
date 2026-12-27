from collections.abc import Iterable

def generate_multiples(number, count):
    if number > 0:
        for multiplier in range(1, count + 1):
            yield number * multiplier
    else:
        print("Number must be positive")


def make_batches(items, batch_size):
    if isinstance(items, Iterable) and batch_size > 0:
        batch = []
        for item in items:
            batch.append(item)
            if len(batch) == batch_size:
                yield batch
                batch = []
        if len(batch) > 0:
            yield batch
    else:
        print("Invalid input")



