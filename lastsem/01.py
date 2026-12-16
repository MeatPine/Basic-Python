import time
import threading

times = {}


def work(name, seconds):
    start = time.perf_counter() - zero
    print(name, "начало", round(start, 2))
    time.sleep(seconds)
    end = time.perf_counter() - zero
    times[name] = (start, end)
    print(name, "конец", round(end, 2))


def task_a():
    work("task_a", 3)


def task_b():
    work("task_b", 5)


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


def main():
    global zero
    for mode in ["По очереди", "Вместе"]:
        print(mode)
        total = 0
        for i in range(3):
            times.clear()
            zero = time.perf_counter()
            if mode == "По очереди":
                task_a()
                task_b()
            else:
                first = threading.Thread(target=task_a)
                second = threading.Thread(target=task_b)
                first.start()
                second.start()
                first.join()
                second.join()

            elapsed = time.perf_counter() - zero
            total += elapsed
            assert len(times) == 2
            assert times["task_a"][1] - times["task_a"][0] >= 2.99
            assert times["task_b"][1] - times["task_b"][0] >= 4.99
            show()
            print("Всего:", round(elapsed, 2), "с")
        print("Среднее:", round(total / 3, 2), "с")


main()

# Последовательно ожидания складываются (8 с), а в двух потоках
# они перекрываются, поэтому хватает примерно 5 с.
