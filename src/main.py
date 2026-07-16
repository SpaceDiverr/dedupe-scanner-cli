"""Точка входа, CLI."""
import argparse
import sys
from pathlib import Path
from algorithm import FileScanner, DuplicateFinder
from utils import print_duplicate_groups, interactive_select_files_to_delete, generate_report

def parse_arguments():
    parser = argparse.ArgumentParser(description="Поиск и удаление дублирующихся файлов.")
    parser.add_argument('--input', type=Path, default=Path.cwd(), help="Директория для сканирования")
    parser.add_argument('--output', type=Path, default=None, help="Файл для сохранения отчёта")
    parser.add_argument('--verbose', action='store_true', help="Подробный вывод")
    return parser.parse_args()

def main():
    args = parse_arguments()
    scanner = FileScanner(args.input)
    try:
        files = scanner.scan()
    except ValueError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    if args.verbose:
        print(f"Найдено файлов: {len(files)}")

    finder = DuplicateFinder()
    groups = finder.find_duplicates(files)

    if not groups:
        print("Дубликаты не найдены.")
        if args.output:
            with open(args.output, 'w') as f:
                f.write("Дубликаты не найдены.\n")
        return

    print_duplicate_groups(groups)
    to_delete = interactive_select_files_to_delete(groups)

    if not to_delete:
        print("Ничего не удалено.")
        return

    print(f"\nБудет удалено {len(to_delete)} файлов. Продолжить? (y/N)")
    if input().strip().lower() == 'y':
        for p in to_delete:
            try:
                p.unlink()
                print(f"Удалён: {p}")
            except OSError as e:
                print(f"Не удалось удалить {p}: {e}", file=sys.stderr)
    else:
        print("Операция отменена.")
        return

    report = generate_report(to_delete)
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"Отчёт сохранён в {args.output}")
    else:
        print("\n" + report)

if __name__ == "__main__":
    main()
