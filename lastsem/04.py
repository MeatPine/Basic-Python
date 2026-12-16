import threading
import time

counter = 0
lock = threading.Lock()


def add():
    global counter
    old = counter
    if delay and old % 1000 == 0:
        time.sleep(0.001)
    counter = old + 1


def increment():
    for i in range(100000):
        if safe:
            with lock:
                add()
        else:
            add()


for safe, delay in [(False, True), (True, True)]:
    print("Блокировка:", safe, "Задержка:", delay)
    total = 0
    for i in range(3):
        counter = 0
        threads = []
        start = time.perf_counter()
        for j in range(5):
            t = threading.Thread(target=increment)
            threads.append(t)
            t.start()
        for t in threads:
            t.join()
        total += time.perf_counter() - start
        print("Счётчик:", counter, "Ожидалось: 500000", counter == 500000)
        if safe:
            assert counter == 500000
    print("Среднее время:", round(total / 3, 4), "с")

# Критическая секция: чтение, прибавление и запись.
# Без защиты два потока могут прочитать одно значение и затереть прибавление.
# Задержка нужна лишь иногда, чтобы это было видно без долгого ожидания.

# with lock пропускает по одному потоку и освобождает замок даже при ошибке.
