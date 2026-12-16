import asyncio


async def worker(number):
    print(number, "выполняется")
    try:
        await asyncio.sleep(10)
    except asyncio.CancelledError:
        print(number, "получен запрос на отмену")
        raise
    return number


async def main():
    tasks = []
    for n in range(1, 6):
        task = asyncio.create_task(worker(n))
        tasks.append(task)
        print(n, "создана")

    await asyncio.sleep(3)
    tasks[0].cancel()
    tasks[1].cancel()

    await asyncio.gather(*tasks, return_exceptions=True)
    for n, task in enumerate(tasks, 1):
        if task.cancelled():
            print(n, "отменена")
        else:
            print(n, "завершена")
            assert task.result() == n
        assert task.cancelled() == (n <= 2)


asyncio.run(main())

# cancel() запрашивает отмену. В точке ожидания возникает CancelledError.
# После обработки снова вызываем raise, чтобы задача осталась отменённой.
