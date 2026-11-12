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