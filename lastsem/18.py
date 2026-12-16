import asyncio
import random
import time


async def fetch_data(source_id):
    async with semaphore:
        print("Запрос к источнику", source_id)
        await asyncio.sleep(random.randint(1, 5))
        if random.random() < 0.25:
            raise ConnectionError("Нет ответа")
        return source_id, f"Данные источника {source_id}"


async def main():
    global semaphore
    semaphore = asyncio.Semaphore(4)
    start = time.perf_counter()
    tasks = [fetch_data(i) for i in range(1, 11)]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    elapsed = time.perf_counter() - start
    errors = []
    success = []
    for n, result in enumerate(results, 1):
        if isinstance(result, Exception):
            errors.append(n)
        else:
            number, data = result
            success.append(number)
            print(number, data)
    assert sorted(success + errors) == list(range(1, 11))
    print("Ошибки у источников:", errors)
    print("Общее время:", round(elapsed, 2), "с")


asyncio.run(main())
