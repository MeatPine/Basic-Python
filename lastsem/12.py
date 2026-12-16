import time
from concurrent.futures import ProcessPoolExecutor


def model(city):
    population, sick = city
    # В условии нет формулы. Используем простой учебный пример:
    # каждый шаг прибавляем 0.1% от оставшейся части населения.
    for i in range(1000):
        sick += (population - sick) * 0.001
    return round(sick)


if __name__ == "__main__":
    for count in [4, 40, 400]:
        cities = [(10000 + i * 100, 10 + i) for i in range(count)]
        first = 0
        second = 0
        for i in range(3):
            start = time.perf_counter()
            a = [model(city) for city in cities]
            first += time.perf_counter() - start

            start = time.perf_counter()
            with ProcessPoolExecutor(max_workers=4) as pool:
                b = list(pool.map(model, cities))
            second += time.perf_counter() - start
            assert a == b
            for city, result in zip(cities, b):
                assert city[1] <= result <= city[0]

        print("Населённых пунктов:", count, "Результаты:", b)
        print("Среднее по очереди:", round(first / 3, 6), "с")
        print("Среднее с пулом:", round(second / 3, 6), "с")
