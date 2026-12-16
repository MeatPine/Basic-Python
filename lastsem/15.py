import time
import asyncio

times = {}


async def work(name, seconds):
    start = time.perf_counter() - zero
    print(name, "начало", round(start, 2))
    await asyncio.sleep(seconds)
    end = time.perf_counter() - zero
    times[name] = (start, end)
    print(name, "конец", round(end, 2))


async def task_a():
    await work("task_a", 3)


async def task_b():
    await work("task_b", 5)


def show():
    events = {}
    print("Время | task_a | task_b")
    for name in times:
        start, end = times[name]
        for t, label in [(start, "START"), (end, "END")]:
            t = round(t, 1)
            if t not in events:
                events[t] = {"task_a": "", "task_b": ""}
            events[t][name] = label

    for t in sorted(events):
        row = events[t]
        print(f"{t:5.1f} | {row['task_a']:6} | {row['task_b']}")

    for name in ["task_a", "task_b"]:
        start, end = times[name]
        bar = " " * round(start * 4) + "=" * round((end - start) * 4)
        print(f"{name}: {bar:35} {start:.2f} - {end:.2f} с")


async def main():
    global zero
    for mode in ["По очереди", "Вместе"]:
        print(mode)
        total = 0
        for i in range(3):
            times.clear()
            zero = time.perf_counter()
            if mode == "По очереди":
                await task_a()
                await task_b()
            else:
                await asyncio.gather(task_a(), task_b())

            elapsed = time.perf_counter() - zero
            total += elapsed
            assert len(times) == 2
            assert times["task_a"][1] - times["task_a"][0] >= 2.99
            assert times["task_b"][1] - times["task_b"][0] >= 4.99
            show()
            print("Всего:", round(elapsed, 2), "с")
        print("Среднее:", round(total / 3, 2), "с")


asyncio.run(main())

# Как и в задаче 1, получается около 8 и 5 с. Пока одна корутина
# ждёт, работает другая. Обе выполняются в одном потоке по очереди.
