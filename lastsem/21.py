import asyncio
import threading
import time
from concurrent.futures import ThreadPoolExecutor


def work(number):
    start = time.perf_counter() - zero
    time.sleep(2)
    end = time.perf_counter() - zero
    results[number] = (start, end)


async def async_work(number):
    start = time.perf_counter() - zero
    await asyncio.sleep(2)
    end = time.perf_counter() - zero
    results[number] = (start, end)


async def run_async():
    await asyncio.gather(*(async_work(n) for n in range(10)))


averages = {}
for mode in ["Последовательно", "threading", "ThreadPoolExecutor", "asyncio"]:
    total = 0
    for i in range(3):
        results = [None] * 10
        zero = time.perf_counter()
        if mode == "Последовательно":
            for n in range(10):
                work(n)
        elif mode == "threading":
            threads = []
            for n in range(10):
                t = threading.Thread(target=work, args=(n,))
                threads.append(t)
                t.start()
            for t in threads:
                t.join()
        elif mode == "ThreadPoolExecutor":
            with ThreadPoolExecutor(max_workers=3) as pool:
                list(pool.map(work, range(10)))
        else:
            asyncio.run(run_async())

        elapsed = time.perf_counter() - zero
        total += elapsed
        print(mode, "время:", round(elapsed, 2), "с")
        for n, (start, end) in enumerate(results, 1):
            assert end - start >= 1.99
            bar = " " * round(start * 2) + "=" * round((end - start) * 2)
            print(f"{n:2} | {start:5.2f} - {end:5.2f} | {bar}")
    averages[mode] = total / 3

print("Способ             | Среднее время")
for mode in averages:
    print(f"{mode:18} | {averages[mode]:.2f} с")

# По очереди удобно выполнять зависимые задачи.
# Потоки подходят для независимых блокирующих запросов.
# Пул ограничивает нагрузку, здесь он выполняет по три запроса.
# asyncio удобно для большого числа запросов с неблокирующим ожиданием.
