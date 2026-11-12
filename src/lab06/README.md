# Лабораторная работа №6 — CLI на argparse

В этой лабе сделал запуск обработки текста и конвертаций через командную строку. Готовые функции использовал из прошлых лабораторных.

## Файлы

- `cli_text.py` — вывод файла и частоты слов.
- `cli_convert.py` — конвертация json ↔ csv и csv → xlsx.
- `src/lib/text.py` — функции анализа текста из ЛР3.
- `src/lab05/` — функции конвертации из ЛР5.
- `data/lab06/samples/` — входные данные.
- `data/out/` — результаты.
- `images/lab06/` — скриншоты.

Все команды запускаются из корня проекта. Для xlsx нужен openpyxl.

## cli_text.py

```python
import argparse
from pathlib import Path
from src.lib.text import normalize, tokenize, count_freq, top_n

def cat(path: str, num: bool) -> None:
    f = Path(path)
    if not f.exists():
        raise FileNotFoundError('Файл не найден')
    
    with open(f, 'r', encoding='utf-8') as read:
        count = 0
        for line in read:
            count += 1
            if num:
                print(f'{count}: {line}', end='')
            else:
                print(line, end='')

def stats(file: str, lim: int) -> None:
    fl = Path(file)
    if not fl.exists():
            raise FileNotFoundError('Файл не найден')
    with fl.open(encoding='utf-8') as reader:
        cont = reader.read()
    freq = count_freq(tokenize(normalize(cont)))
    for word, amount in top_n(freq, lim):
        print(word, amount)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(
        description='Вывод файлов и подсчёт частот слов'
    )
    actions = cli.add_subparsers(dest='command', required=True)

    view_parser = actions.add_parser(
        'cat', help='Показать содержимое файла'
    )
    view_parser.add_argument(
        '--input', required=True, help='Путь к файлу'
    )
    view_parser.add_argument(
        '-n', action='store_true', help='Добавить номера строк'
    )

    frequency_parser = actions.add_parser(
        'stats', help='Показать самые частые слова'
    )
    frequency_parser.add_argument(
        '--input', required=True, help='Путь к текстовому файлу'
    )
    frequency_parser.add_argument(
        '--top', type=int, default=5, help='Количество слов в топе'
    )

    options = cli.parse_args()

    try:
        if options.command == 'cat':
            cat(options.input, options.n)

        elif options.command == 'stats':
            if options.top <= 0:
                cli.error('--top должен быть больше 0')

            stats(options.input, options.top)

    except FileNotFoundError as error:
        print('нет файла')
```

### cat — вывод файла

`--input` задаёт путь к файлу, флаг `-n` включает номера строк.

Проверка:

```bash
python -m src.lab06.cli_text cat --help
python3 -m src.lab06.cli_text cat --input data/lab06/samples/people.csv -n
```

![Вывод файла и нумерация строк](../../images/lab06/03.png)

### stats — частоты слов

`--input` задаёт текстовый файл, `--top` — количество слов для вывода. Если `--top` не указан, используется 5.

Проверка значения по умолчанию и своего размера топа:

```bash
python -m src.lab06.cli_text stats --help
python3 -m src.lab06.cli_text stats --input data/lab06/samples/people.txt --top 2
```

![Частоты слов](../../images/lab06/06.png)



## cli_convert.py

```bash
python -m src.lab06.cli_text cat --help
python3 -m src.lab06.cli_text cat --input data/lab06/samples/people.csv -n
```
![](../../images/lab06/07.png)
У всех трёх подкоманд два обязательных параметра:

| Параметр | Назначение |
|---|---|
| `--in` | Входной файл |
| `--out` | Выходной файл |

```python
import argparse
from pathlib import Path
from src.lab05.json_csv import json_to_csv, csv_to_json
from src.lab05.csv_xlsx import csv_to_xlsx

def main():
    cl = argparse.ArgumentParser(description='Конверtion данных')
    actions = cl.add_subparsers(dest='command', required=True)

    p1 = actions.add_parser('json2csv', help='конвертация json в csv')
    p1.add_argument("--in", dest="input", required=True, help='Входной json')
    p1.add_argument('--out', dest='output', required=True, help='выходной csv')

    p2 = actions.add_parser('csv2json')
    p2.add_argument("--in", dest="input", required=True)
    p2.add_argument("--out", dest="output", required=True)

    p3 = actions.add_parser("csv2xlsx")
    p3.add_argument("--in", dest="input", required=True)
    p3.add_argument("--out", dest="output", required=True)

    args = cl.parse_args()

    try:
        if args.command == 'json2csv':
            json_to_csv(args.input, args.output)
        elif args.command == 'csv2json':
            csv_to_json(args.input, args.output)
        elif args.command == 'csv2xlsx':
            csv_to_xlsx(args.input, args.output)
        else:
            cl.print_help()
    except FileNotFoundError:
        print('файла нет')

if __name__ == '__main__':
    main()
```

### json2csv



```bash
python3 -m src.lab06.cli_convert json2csv --in data/lab06/samples/people.json --out data/lab06/out/people_from_json.csv

```

![Конвертация json в csv](../../images/lab06/08.png)

### csv2json

```bash
python3 -m src.lab06.cli_convert csv2json --in data/lab06/samples/people.csv --out data/lab06/out/people_from_csv.json

```

В json сохраняются все записи. Числа остаются строками, потому что DictReader читает значения csv как строки.

![Конвертация csv в json](../../images/lab06/10.png)

### csv2xlsx

```bash
python3 -m src.lab06.cli_convert csv2xlsx --in data/lab06/samples/people.csv --out data/lab06/out/people.xlsx
```


![Полученный xlsx файл](../../images/lab06/12.png)

### Справка

```bash
python3 -m src.lab06.cli_convert json2csv --help
python3 -m src.lab06.cli_convert csv2json --help
python3 -m src.lab06.cli_convert csv2xlsx --help
```

![Справка cli_convert](../../images/lab06/099.png)

