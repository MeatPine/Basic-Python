import threading
import time


class BankAccount:
    def __init__(self, balance, safe):
        self.balance = balance
        self.safe = safe
        self.lock = threading.Lock()
        self.history = []

    def change(self, amount):
        old = self.balance
        if old + amount < 0:
            self.history.append((amount, False))
            return False

        time.sleep(0.005)
        self.balance = old + amount
        self.history.append((amount, True))
        return True

    def operation(self, amount):
        if self.safe:
            with self.lock:
                return self.change(amount)
        return self.change(amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Неверная сумма")
        return self.operation(-amount)



def run(safe):
    start = 10000
    account = BankAccount(start, safe)
    threads = []
    for i in range(20):
        t = threading.Thread(target=account.withdraw, args=(1000,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    expected = start
    success = 0
    correct = True
    for amount, ok in account.history:
        if ok:
            expected += amount
            success += 1
            print(amount, "выполнено")
        else:
            print(amount, "отказ")
            if expected + amount >= 0:
                correct = False
        if expected < 0:
            correct = False

    correct = correct and len(account.history) == 20 and expected == account.balance
    print("Начальный баланс:", start)
    print("Успешно:", success, "Отклонено:", 20 - success)
    print("Итог:", account.balance, "По журналу:", expected)
    print("Проверка:", correct)
    if safe:
        assert correct and success == 10 and account.balance == 0


print("Без блокировки:")
run(False)
print("С блокировкой:")
run(True)

# Без lock несколько потоков могут взять один старый баланс.
# Тогда часть операций попадёт в журнал, но потеряется в балансе.
