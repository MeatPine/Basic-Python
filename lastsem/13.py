import multiprocessing as mp
import random


def stats(numbers):
    total = sum(numbers)
    return total, total / len(numbers), min(numbers), max(numbers)


def first(outbox, inbox):
    random.seed(42)
    numbers = [random.randint(1, 100) for i in range(100)]
    if inbox is None:
        outbox.send(numbers)
        result = outbox.recv()
    else:
        outbox.put(numbers)
        result = inbox.get()
        inbox.close()
    outbox.close()
    assert result == stats(numbers)
    print("Сумма, среднее, минимум, максимум:", result)


def second(inbox, outbox):
    if outbox is None:
        numbers = inbox.recv()
        inbox.send(stats(numbers))
    else:
        numbers = inbox.get()
        outbox.put(stats(numbers))
        outbox.close()
    inbox.close()


if __name__ == "__main__":
    for mode in ["Pipe", "Queue"]:
        print(mode)
        if mode == "Pipe":
            a, b = mp.Pipe()
            p1 = mp.Process(target=first, args=(a, None))
            p2 = mp.Process(target=second, args=(b, None))
        else:
            a = mp.Queue()
            b = mp.Queue()
            p1 = mp.Process(target=first, args=(a, b))
            p2 = mp.Process(target=second, args=(a, b))

        p1.start()
        p2.start()
        a.close()
        b.close()
        p1.join()
        p2.join()
        assert p1.exitcode == 0 and p2.exitcode == 0

# Pipe даёт два конца одного двустороннего канала.
# Для Queue используем разные очереди для вопроса и ответа,
# чтобы процесс не забрал своё сообщение.
