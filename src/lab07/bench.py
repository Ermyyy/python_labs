
import argparse
import csv
import random
import signal
import timeit
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab07.search import (
    linear_search,
    binary_search,
    two_sum_brute,
    two_sum_fast,
)
from src.lab07.sorting import (
    bubble_sort,
    insertion_sort,
    selection_sort,
)


def time_limit_handler(signum, frame):
    raise TimeoutError("Время выполнения превышено")


def measure_time(func, limit=None):
    """Измеряет время одного запуска функции."""
    if limit is None:
        elapsed = timeit.timeit(func, number=1)
        return f"{elapsed:.6f}"

    old_handler = signal.signal(signal.SIGALRM, time_limit_handler)

    try:
        signal.setitimer(signal.ITIMER_REAL, limit)
        elapsed = timeit.timeit(func, number=1)
        return f"{elapsed:.6f}"

    except TimeoutError:
        return f"> {limit} с"

    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_handler)


def bench_sorts(sizes=(1000, 10000, 100000), limit=60):
    """Сравнение скорости алгоритмов сортировки."""
    results = []

    algorithms = [
        ("sorted", sorted),
        ("bubble_sort", bubble_sort),
        ("insertion_sort", insertion_sort),
        ("selection_sort", selection_sort),
    ]

    for size in sizes:
        numbers = [
            random.randint(-1000000, 1000000)
            for _ in range(size)
        ]

        for name, func in algorithms:
            print(f"Проверяем {name}, размер: {size}", flush=True)

            if name == "sorted":
                elapsed = measure_time(lambda: func(numbers))
            else:
                elapsed = measure_time(
                    lambda: func(numbers), limit=limit
                )

            results.append(("sorting", size, name, elapsed))
            print(f"Время: {elapsed} сек.", flush=True)

    return results


def bench_search(size=100000, queries=10000):
    """Измеряет время поиска для нескольких запросов."""
    results = []

    numbers = [
        random.randint(-1000000, 1000000)
        for _ in range(size)
    ]

    targets = [
        random.choice(numbers)
        for _ in range(queries)
    ]

    print("Измеряем время сортировки для бинарного поиска...")
    elapsed = measure_time(lambda: sorted(numbers))
    results.append(("search", size, "preparation", elapsed))

    ordered = sorted(numbers)

    print("Запускаем линейный поиск...")
    elapsed = measure_time(
        lambda: [linear_search(numbers, x) for x in targets]
    )
    results.append(("search", size, "linear_search", elapsed))
    print(f"Линейный поиск: {elapsed} сек.", flush=True)

    print("Запускаем бинарный поиск...")
    elapsed = measure_time(
        lambda: [binary_search(ordered, x) for x in targets]
    )
    results.append(("search", size, "binary_search", elapsed))
    print(f"Бинарный поиск: {elapsed} сек.", flush=True)

    return results


def bench_two_sum(sizes=(1000, 10000)):
    """Сравнивает обычный и быстрый поиск пары."""
    results = []

    algorithms = [
        ("two_sum_brute", two_sum_brute),
        ("two_sum_fast", two_sum_fast),
    ]

    for size in sizes:
        numbers = [
            random.randint(-1000000, 1000000)
            for _ in range(size)
        ]

        target = numbers[0] + numbers[1]

        for name, func in algorithms:
            print(f"Two Sum: {name}, элементов: {size}", flush=True)

            elapsed = measure_time(
                lambda: func(numbers, target)
            )

            results.append(("two_sum", size, name, elapsed))
            print(f"Время: {elapsed} сек.", flush=True)

    return results


def print_table(results):
    """Выводит результаты в виде таблицы."""
    print("\nРЕЗУЛЬТАТЫ ИЗМЕРЕНИЙ")
    print("-" * 65)
    print(f"{'Задача':<12} {'Размер':>10} {'Алгоритм':<22} {'Время, с':>12}")
    print("-" * 65)

    last_task = None

    for task, size, name, elapsed in results:
        if last_task is not None and task != last_task:
            print("-" * 65)

        print(f"{task:<12} {size:>10} {name:<22} {elapsed:>12}")
        last_task = task

    print("-" * 65)


def main(show_only=False):
    """Проводит замеры или читает сохранённые результаты."""
    csv_path = Path("data/lab07/bench.csv")

    if show_only:
        with csv_path.open(encoding="utf-8", newline="") as file:
            results = [
                (
                    row["task"],
                    int(row["n"]),
                    row["impl"],
                    row["seconds"],
                )
                for row in csv.DictReader(file)
            ]

    else:
        random.seed(42)

        results = []
        results.extend(bench_sorts())
        results.extend(bench_search())
        results.extend(bench_two_sum())

        csv_path.parent.mkdir(parents=True, exist_ok=True)

        write_csv(
            results,
            csv_path,
            header=("task", "n", "impl", "seconds"),
        )

        print(f"\nТаблица сохранена в {csv_path}")

    print_table(results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Сравнение производительности алгоритмов"
    )

    parser.add_argument(
        "--show",
        action="store_true",
        help="Показать сохранённые измерения без нового запуска",
    )

    args = parser.parse_args()
    main(show_only=args.show)
