from multiprocessing import cpu_count, Process, Queue

import redis

redis_connection = redis.Redis(host="localhost", port=6379, decode_responses=True)

BATCH_SIZE = 10000

def optimize_collatz_calculation(func):
    def wrapper(number: int):
        key = str(number)

        cached = redis_connection.get(key)
        if cached is not None:
            return int(cached)

        result = func(number)
        redis_connection.set(key, result)
        return result

    return wrapper

def collatz_calculation(number: int) -> int:
    if number % 2 == 0:
        return number // 2
    else:
        return number * 3 + 1

@optimize_collatz_calculation
def collatz_steps(number: int) -> int:
    steps = 0
    while number != 1:
        if redis_connection.get(str(number)) is not None:
            return steps
        number = collatz_calculation(number)
        steps += 1

    return steps

def worker(task_queue: Queue, result_queue: Queue):
    for batch in iter(task_queue.get, None):
        batch_results = []
        for number in batch:
            steps = collatz_steps(number)
            batch_results.append(f"Number {number} takes {steps} steps")
        result_queue.put(batch_results)

def main():
    start, end = 3, 1_000_001
    task_queue = Queue()
    result_queue = Queue()
    processes = []

    for _ in range(cpu_count()):
        p = Process(target=worker, args=(task_queue, result_queue))
        p.start()
        processes.append(p)

    batch = []
    for number in range(start, end):
        batch.append(number)
        if len(batch) == BATCH_SIZE:
            task_queue.put(batch)
            batch = []
    if batch:
        task_queue.put(batch)

    for _ in range(cpu_count()):
        task_queue.put(None)

    total_numbers = end - start
    collected = 0
    while collected < total_numbers:
        batch_results = result_queue.get()
        for line in batch_results:
            print(line)
            collected += 1

    for p in processes:
        p.join()

if __name__ == "__main__":
    main()