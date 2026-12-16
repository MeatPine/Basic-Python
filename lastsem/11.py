import multiprocessing as mp
import time
from concurrent.futures import ProcessPoolExecutor
import math

def calculate_factorial(number):
    if not isinstance(number, int) or number < 0:
        raise ValueError("Нужно целое неотрицательное число")
    result = 1
    for i in range(2, number + 1):
        result *= i
    return result


def checked(number):
    try:
        return calculate_factorial(number)
    except (ValueError, TypeError) as error:
        return str(error)


def worker(index, value, queue):
    queue.put((index, checked(value)))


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
    data = list(range(100, 2100, 100))
    expected = None
    averages = []
    for mode in ['Последовательно', 'Процессы', 'Пул']:
        total = 0
        for i in range(3):
            start = time.perf_counter()
            if mode == "Последовательно":
                results = [checked(value) for value in data]
            elif mode == "Процессы":
                results = parallel(data)
            else:
                with ProcessPoolExecutor(max_workers=4) as pool:
                    results = list(pool.map(checked, data))
            total += time.perf_counter() - start
            if expected is None:
                expected = results
            assert results == expected
        averages.append(total / 3)
        print(mode, "среднее время:", round(total / 3, 5), "с")
        for n, result in zip(data, results):
            if isinstance(result, str):
                print(n, result)
            else:
                assert result == math.factorial(n)
        print("Получено результатов:", len(results))
    print("Результаты совпали.")
    print("Разница между 20 процессами и пулом, с:", round(averages[1] - averages[2], 5))
    # Пул повторно использует четыре процесса вместо запуска двадцати.
