import threading


class BankAccount:
    def __init__(self, lock):
        self.balance = 10000
        self.lock = lock

    def get_balance(self):
        with self.lock:
            return self.balance

    def withdraw(self, amount):
        with self.lock:
            if 0 < amount <= self.balance:
                self.balance -= amount
                return True
            return False

    def withdraw_with_report(self, amount):
        with self.lock:
            print("До снятия:", self.balance, "Запрошено:", amount)
            ok = self.withdraw(amount)
            print("Успех:", ok, "Остаток:", self.get_balance())


for lock in [threading.RLock(), threading.Lock()]:
    account = BankAccount(lock)
    t = threading.Thread(target=account.withdraw_with_report, args=(1000,), daemon=True)
    t.start()
    t.join(timeout=1)
    if t.is_alive():
        print("Lock: поток ждёт блокировку, которую сам занял.")
    else:
        assert account.balance == 9000
        print("RLock: отчёт готов.")

# RLock можно повторно захватить в том же потоке.
# Тайм-аут ограничивает ожидание, а daemon позволяет программе завершиться.
