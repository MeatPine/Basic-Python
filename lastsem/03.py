import threading
import time

counter = 0


def add():
    global counter
    old = counter
    if delay and old % 1000 == 0:
        time.sleep(0.001)
    counter = old + 1


def increment():
    for i in range(100000):
        add()


for delay in [False, True]:
    print("Задержка:", delay)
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
    print("Среднее время:", round(total / 3, 4), "с")

# Критическая секция: чтение, прибавление и запись.
# Без защиты два потока могут прочитать одно значение и затереть прибавление.
# Задержка нужна лишь иногда, чтобы это было видно без долгого ожидания.
