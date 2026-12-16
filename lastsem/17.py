import asyncio
import random
import time

active = 0
peak = 0


async def process_order(number, delay, semaphore):
    global active, peak
    async with semaphore:
        active += 1
        peak = max(peak, active)
        print("Заказ:", number, "Одновременно:", active)
        try:
            await asyncio.sleep(delay)
            return number
        finally:
            active -= 1


async def main():
    global peak
    delays = [random.randint(1, 4) for i in range(15)]
    for limit in [1, 3, 5, 15]:
        total = 0
        for i in range(3):
            peak = 0
            semaphore = asyncio.Semaphore(limit)
            tasks = []
            for n, delay in enumerate(delays, 1):
                tasks.append(process_order(n, delay, semaphore))

            start = time.perf_counter()
            results = await asyncio.gather(*tasks)
            total += time.perf_counter() - start
            assert results == list(range(1, 16))
            assert peak <= limit and active == 0
            print("Максимум одновременно:", peak)
        print("Лимит:", limit, "Среднее:", round(total / 3, 2), "с")


asyncio.run(main())

# Семафор ограничивает число заказов внутри блока.
# При выходе из async with разрешение освобождается.
