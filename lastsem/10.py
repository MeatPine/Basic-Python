import multiprocessing as mp
import time
import random

def process_chunk(data):
    return min(data), max(data), sum(data)


def combine(results):
    low = min(row[0] for row in results)
    high = max(row[1] for row in results)
    total = sum(row[2] for row in results)
    return low, high, total


def worker(index, value, queue):
    queue.put((index, process_chunk(value)))


def parallel(data):
    queue = mp.Queue()
    processes = []
    for index, value in enumerate(data):
        p = mp.Process(target=worker, args=(index, value, queue))
        processes.append(p)
        p.start()

    results = [None] * len(data)
    for p in processes:
        index, result = queue.get()
        results[index] = result
    for p in processes:
        p.join()
    queue.close()
    return results



if __name__ == "__main__":
    numbers = [random.randint(0, 100) for i in range(10000000)]
    size = len(numbers) // 4
    data = []
    for i in range(4):
        data.append(numbers[i * size:(i + 1) * size])
    check = process_chunk(numbers)
    expected = None
    averages = []
    for mode in ['Последовательно', 'Процессы']:
        total = 0
        for i in range(3):
            start = time.perf_counter()
            if mode == "Последовательно":
                results = [process_chunk(value) for value in data]
            elif mode == "Процессы":
                results = parallel(data)

            total += time.perf_counter() - start
            if expected is None:
                expected = results
            assert results == expected
        averages.append(total / 3)
        print(mode, "среднее время:", round(total / 3, 5), "с")
        answer = combine(results)
        print("Минимум, максимум, сумма:", answer)
        assert answer == check
    print("Результаты совпали.")
    print("Ускорение:", round(averages[0] / averages[1], 2))
