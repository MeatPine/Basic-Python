import threading
import time
from queue import Queue

orders = Queue()
done = []
lock = threading.Lock()


def producer(number):
    for i in range(5):
        code = number * 5 + i + 1
        orders.put((code, "Товар " + str(i + 1), i + 1))


def consumer(number):
    while True:
        order = orders.get()
        try:
            if order is None:
                return
            code, name, count = order
            time.sleep(0.1)
            with lock:
                done.append(code)
                print("Работник", number, "заказ", code, name, count, "шт.")
        finally:
            orders.task_done()


workers = []
for i in range(3):
    t = threading.Thread(target=consumer, args=(i + 1,))
    workers.append(t)
    t.start()

producers = []
for i in range(2):
    t = threading.Thread(target=producer, args=(i,))
    producers.append(t)
    t.start()

for t in producers:
    t.join()
for t in workers:
    orders.put(None)

orders.join()
for t in workers:
    t.join()

assert sorted(done) == list(range(1, 11))
print("Все заказы обработаны по одному разу.")

# Queue сама синхронизирует добавление и получение заказов.
# None означает конец работы для одного потребителя.
