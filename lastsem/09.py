import multiprocessing as mp
import time


def calculate(number):
    total = 0
    for i in range(1, number + 1):
        total += i * i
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



if __name__ == "__main__":
    data = [500000, 600000, 700000, 800000]
    expected = None
    averages = []
    for mode in ['Последовательно', 'Процессы']:
        total = 0
        for i in range(3):
            start = time.perf_counter()
            if mode == "Последовательно":
                results = [calculate(value) for value in data]
            elif mode == "Процессы":
                results = parallel(data)

            total += time.perf_counter() - start
            if expected is None:
                expected = results
            assert results == expected
        averages.append(total / 3)
        print(mode, "среднее время:", round(total / 3, 5), "с")
        print(results)
    print("Результаты совпали.")
    print("Ускорение:", round(averages[0] / averages[1], 2))
    # На маленьких диапазонах запуск процессов и обмен данными
    # могут занять больше времени, чем сами вычисления.
