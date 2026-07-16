

"""Вспомогательные функции: вывод, выбор файлов, отчёт."""
from pathlib import Path
from typing import List, Dict


def format_size(size_bytes: int) -> str:
    for unit in ['Б', 'КБ', 'МБ', 'ГБ']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} ТБ"


def print_duplicate_groups(groups: Dict[str, List[Path]]) -> None:
    if not groups:
        print("Дубликаты не найдены.")
        return
    print("\nНайдены дублирующиеся файлы:\n")
    for idx, (hash_val, paths) in enumerate(groups.items(), start=1):
        total_size = sum(p.stat().st_size for p in paths)
        print(f"Группа #{idx} (хеш: {hash_val[:8]}..., суммарный размер: {format_size(total_size)})")
        for i, p in enumerate(paths, start=1):
            print(f"  {i}. {p}")
        print()


def interactive_select_files_to_delete(groups: Dict[str, List[Path]]) -> List[Path]:
    to_delete = []
    for hash_val, paths in groups.items():
        print(f"\nГруппа (хеш: {hash_val[:8]}...):")
        for i, p in enumerate(paths, start=1):
            print(f"  {i}. {p}  ({format_size(p.stat().st_size)})")
        print("Введите номера файлов для удаления (например, 1 3 5), 'keep' или 'delall'.")
        choice = input("Ваш выбор: ").strip().lower()
        if choice == 'keep':
            continue
        elif choice == 'delall':
            to_delete.extend(paths)
        else:
            try:
                numbers = [int(x) for x in choice.split()]
                for num in numbers:
                    if 1 <= num <= len(paths):
                        to_delete.append(paths[num - 1])
                    else:
                        print(f"Номер {num} вне диапазона (1-{len(paths)}), пропущен.")
            except ValueError:
                print("Некорректный ввод. Пропускаем группу.")
    return to_delete

def generate_report(deleted_paths: List[Path]) -> str:
    total_freed = sum(p.stat().st_size for p in deleted_paths)
    lines = [
        "=== ОТЧЁТ ОБ ОСВОБОЖДЁННОМ ПРОСТРАНСТВЕ ===",
        f"Удалено файлов: {len(deleted_paths)}",
        f"Освобождено места: {format_size(total_freed)}",
        "\nУдалённые файлы:"
    ]
    lines.extend(f"  - {p}" for p in deleted_paths)
    return "\n".join(lines)



