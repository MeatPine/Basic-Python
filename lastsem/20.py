import asyncio
import time


async def work(name, blocking):
    print(name, "начало")
    if blocking:
        time.sleep(3)
    else:
        await asyncio.sleep(3)
    print(name, "конец")
    return name


async def worker_a(blocking):
    return await work("A", blocking)


async def worker_b(blocking):
    return await work("B", blocking)


async def main():
    for blocking in [True, False]:
        print("Блокирующее ожидание:", blocking)
        total = 0
        for i in range(3):
            start = time.perf_counter()
            results = await asyncio.gather(worker_a(blocking), worker_b(blocking))
            total += time.perf_counter() - start
            assert results == ["A", "B"]
        print("Среднее:", round(total / 3, 2), "с")


asyncio.run(main())

# time.sleep останавливает поток событийного цикла: сначала A, потом B (6 с).
# await asyncio.sleep отдаёт управление циклу, и ожидания перекрываются (3 с).
