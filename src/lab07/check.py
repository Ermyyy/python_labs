
import random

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


# Количество успешно выполненных тестов
total_checks = 0


def check_sorting(fn, trials=100) -> None:
    """Тестирование сортировки на разных списках."""
    global total_checks

    samples = [[], [5], [3, 3], [-3, 0, -1], [3, 2, 1]]

    for _ in range(trials):
        size = random.randint(0, 50)
        values = [random.randint(-100, 100) for _ in range(size)]
        samples.append(values)

    for values in samples:
        before = list(values)
        actual = fn(values)

        assert actual == sorted(before), (
            f"Ошибка сортировки {fn.__name__}: "
            f"вход={before}, результат={actual}"
        )

        assert values == before, (
            f"{fn.__name__}: исходные данные изменились"
        )

        assert actual is not values, (
            f"{fn.__name__}: не создан новый список"
        )

        total_checks += 1


def check_search() -> None:
    """Тестирование линейного и бинарного поиска."""
    global total_checks

    samples = [[], [5], [3, 3], [-3, 0, -1], [1, 2], [2, 1]]

    for _ in range(100):
        size = random.randint(0, 50)
        values = [random.randint(-100, 100) for _ in range(size)]
        samples.append(values)

    for values in samples:
        ordered = sorted(values)

        targets = [-101, 101]

        if values:
            targets.append(ordered[0])
            targets.append(ordered[-1])
            targets.append(random.choice(values))

        for target in targets:
            try:
                expected_index = values.index(target)
            except ValueError:
                expected_index = -1

            actual = linear_search(values, target)

            assert actual == expected_index, (
                f"Линейный поиск: список={values}, "
                f"число={target}, ожидалось={expected_index}, "
                f"получено={actual}"
            )

            total_checks += 1

            actual = binary_search(ordered, target)

            error_info = (
                f"Бинарный поиск: список={ordered}, "
                f"число={target}, результат={actual}"
            )

            if expected_index == -1:
                assert actual == -1, error_info
            else:
                assert 0 <= actual < len(ordered), error_info
                assert ordered[actual] == target, error_info

            total_checks += 1


def check_two_sum(trials=100) -> None:
    """Проверка двух способов поиска пары."""
    global total_checks

    samples = [[], [5], [3, 3], [0, 0], [-3, 5], [-3, -1, 2]]

    for _ in range(trials):
        size = random.randint(0, 30)
        values = [random.randint(-50, 50) for _ in range(size)]
        samples.append(values)

    for values in samples:
        targets = [201, 0, random.randint(-100, 100)]

        if len(values) >= 2:
            targets.append(values[0] + values[1])

        for target in targets:
            valid_pairs = []

            for i in range(len(values)):
                for j in range(i + 1, len(values)):
                    if values[i] + values[j] == target:
                        valid_pairs.append((i, j))

            brute_result = two_sum_brute(values, target)
            fast_result = two_sum_fast(values, target)

            error_info = (
                f"Two Sum: список={values}, сумма={target}, "
                f"перебор={brute_result}, словарь={fast_result}"
            )

            if valid_pairs:
                assert brute_result in valid_pairs, error_info
                assert fast_result in valid_pairs, error_info
            else:
                assert brute_result is None, error_info
                assert fast_result is None, error_info

            total_checks += 2


if __name__ == "__main__":
    random.seed(42)
    total_checks = 0

    for algorithm in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(algorithm)

    check_search()
    check_two_sum()

    print(f"Тестирование завершено: {total_checks} проверок успешно")
