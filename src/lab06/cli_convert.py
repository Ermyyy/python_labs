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