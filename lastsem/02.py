import threading
import time
from concurrent.futures import ThreadPoolExecutor

lock = threading.Lock()
active = 0
peak = 0


def download(number):
    global active, peak
    name = f"file_{number}.txt"
    with lock:
        active += 1
        peak = max(peak, active)
        print("Начало:", name)

    start = time.perf_counter()
    time.sleep(0.2 + number * 0.02)
    elapsed = time.perf_counter() - start
    with lock:
        active -= 1
        print("Загружен:", name)
    return name, elapsed


def worker(number):
    results[number - 1] = download(number)


for mode in ["По очереди", "Потоки", "Пул"]:
    total = 0
    for i in range(3):
        print(mode)
        peak = 0
        results = [None] * 10
        start = time.perf_counter()
        if mode == "По очереди":
            for n in range(1, 11):
                worker(n)
        elif mode == "Потоки":
            threads = []
            for n in range(1, 11):
                t = threading.Thread(target=worker, args=(n,))
                threads.append(t)
                t.start()
            for t in threads:
                t.join()
        else:
            with ThreadPoolExecutor(max_workers=3) as pool:
                results = list(pool.map(download, range(1, 11)))

        elapsed = time.perf_counter() - start
        total += elapsed
        for n, (name, seconds) in enumerate(results, 1):
            assert name == f"file_{n}.txt"
            print(name, round(seconds, 3), "с")
        print("Максимум одновременно:", peak, "Время:", round(elapsed, 3))
        if mode == "Пул":
            assert peak <= 3
    print("Среднее:", round(total / 3, 3), "с")

# В пуле работают только три потока, остальные загрузки ждут очереди.
