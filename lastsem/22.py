import multiprocessing as mp
import time
import threading
import asyncio

def calculate(number):
    total = 0
    for i in range(1, number + 1):
        total += i ** 2 + i ** 3
    return total


def worker(index, value, queue):
    queue.put((index, calculate(value)))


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

def thread_worker(index, number, results):
    results[index] = calculate(number)


def threaded(data):
    results = [None] * len(data)
    threads = []
    for i, n in enumerate(data):
        t = threading.Thread(target=thread_worker, args=(i, n, results))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return results


async def task(number):
    return calculate(number)


async def run_async(data):
    return await asyncio.gather(*(task(n) for n in data))


if __name__ == "__main__":
    data = [500000, 600000, 700000, 800000]
    expected = None
    averages = []
    for mode in ['Последовательно', 'Потоки', 'Процессы', 'asyncio']:
        total = 0
        for i in range(3):
            start = time.perf_counter()
            if mode == "Последовательно":
                results = [calculate(value) for value in data]
            elif mode == "Процессы":
                results = parallel(data)
            elif mode == "Потоки":
                results = threaded(data)
            else:
                results = asyncio.run(run_async(data))
            total += time.perf_counter() - start
            if expected is None:
                expected = results
            assert results == expected
        averages.append(total / 3)
        print(mode, "среднее время:", round(total / 3, 5), "с")
        print(results)
    print("Результаты совпали.")
    for n, result in zip(data, expected):
        squares = n * (n + 1) * (2 * n + 1) // 6
        cubes = (n * (n + 1) // 2) ** 2
        assert result == squares + cubes
    print("Быстрее в этом запуске:", ['Последовательно', 'Потоки', 'Процессы', 'asyncio'][averages.index(min(averages))])
    # Для тяжёлых вычислений процессы могут использовать разные ядра.
    # В обычном CPython с GIL потоки удобны для ожидания ввода-вывода.
    # Здесь нет await внутри расчёта, поэтому asyncio выполняет их по очереди.
