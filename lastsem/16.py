import asyncio
import random
import time

starts = []
ends = []
delays = {}


async def process_order(order_id):
    print("Начало заказа", order_id)
    starts.append(order_id)
    await asyncio.sleep(delays[order_id])
    ends.append(order_id)
    return order_id, "готов"


async def main():
    ids = list(range(1, 11))
    for n in ids:
        delays[n] = random.randint(1, 4)

    for mode in ["По очереди", "Вместе"]:
        total = 0
        for i in range(3):
            starts.clear()
            ends.clear()
            start = time.perf_counter()
            if mode == "По очереди":
                results = []
                for n in ids:
                    results.append(await process_order(n))
            else:
                results = await asyncio.gather(*(process_order(n) for n in ids))

            total += time.perf_counter() - start
            print("Начали:", starts)
            print("Закончили:", ends)
            print("Результаты:", results)
            assert sorted(starts) == sorted(ends) == ids
            assert results == [(n, "готов") for n in ids]
        print(mode, "среднее:", round(total / 3, 2), "с")


asyncio.run(main())

# Заказы ждут разное время, поэтому последний может закончиться первым.
# gather возвращает результаты в порядке передачи задач.
