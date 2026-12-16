import multiprocessing as mp
import time


def withdraw(balance):
    old = balance.value
    if old < 100:
        return False
    time.sleep(0.001)
    balance.value = old - 100
    return True


def worker(balance, lock, queue):
    success = 0
    for i in range(100):
        if lock is None:
            ok = withdraw(balance)
        else:
            with lock:
                ok = withdraw(balance)
        if ok:
            success += 1
    queue.put(success)


if __name__ == "__main__":
    for safe in [False, True]:
        balance = mp.Value("i", 100000, lock=False)
        lock = mp.Lock() if safe else None
        queue = mp.Queue()
        processes = []
        for i in range(10):
            p = mp.Process(target=worker, args=(balance, lock, queue))
            processes.append(p)
            p.start()

        success = 0
        for p in processes:
            success += queue.get()
        for p in processes:
            p.join()
        queue.close()

        expected = 100000 - success * 100
        print("Блокировка:", safe)
        print("Успешно:", success, "Отказов:", 1000 - success)
        print("Баланс:", balance.value, "Ожидалось:", expected)
        print("Совпадает:", balance.value == expected)
        if safe:
            assert success == 1000 and balance.value == 0

# Без общего замка процессы могут прочитать один баланс
# и записать одинаковый остаток вместо двух снятий.
