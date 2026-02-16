"""
Скрипт для извлечения переменных из технического задания
и формирования путей для условий шаговых программ Siemens PCS7.
"""

import re
import sys
from pathlib import Path


def extract_variables(text: str) -> list[str]:
    """
    Извлекает переменные из текста.
    Паттерн: 3 буквы + 2 цифры + 2 буквы + 3 цифры (например HHG01AA001)
    """
    pattern = r'\b[A-Z]{3}\d{2}[A-Z]{2}\d{3}\b'
    variables = re.findall(pattern, text, re.IGNORECASE)
    # Убираем дубликаты, сохраняя порядок
    seen = set()
    unique_vars = []
    for var in variables:
        var_upper = var.upper()
        if var_upper not in seen:
            seen.add(var_upper)
            unique_vars.append(var_upper)
    return unique_vars


def save_variables(variables: list[str], output_file: Path) -> None:
    """Сохраняет список переменных в файл, каждая с новой строки."""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(variables))
    print(f"Переменные сохранены в: {output_file}")


def save_paths(variables: list[str], output_file: Path) -> None:
    """Формирует и сохраняет пути для каждой переменной."""
    # Заменяем первую букву после цифр на L (позиция 5 в строке)
    # HHG01AA001 -> HHG01LA001
    modified_vars = [var[:5] + 'L' + var[6:] for var in variables]
    paths = [f"Logic\\Logic\\\\{var}\\Trip_OFF.Out.Value" for var in modified_vars]
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(paths))
    print(f"Пути сохранены в: {output_file}")


def main():
    # Определяем директорию скрипта для сохранения файлов
    script_dir = Path(__file__).parent
    
    print("=" * 60)
    print("Извлечение переменных для условий шаговых программ PCS7")
    print("=" * 60)
    print("\nВведите текст задания (для завершения введите пустую строку дважды):\n")
    
    # Считываем многострочный ввод
    lines = []
    empty_count = 0
    while True:
        try:
            line = input()
            if line == "":
                empty_count += 1
                if empty_count >= 2:
                    break
                lines.append(line)
            else:
                empty_count = 0
                lines.append(line)
        except EOFError:
            break
    
    text = '\n'.join(lines)
    
    if not text.strip():
        print("Ошибка: текст не введён!")
        sys.exit(1)
    
    # Извлекаем переменные
    variables = extract_variables(text)
    
    if not variables:
        print("Переменные не найдены в тексте!")
        sys.exit(1)
    
    print(f"\nНайдено переменных: {len(variables)}")
    print("Список переменных:")
    for var in variables:
        print(f"  - {var}")
    
    # Сохраняем результаты
    variables_file = script_dir / "variables.txt"
    paths_file = script_dir / "paths.txt"
    
    save_variables(variables, variables_file)
    save_paths(variables, paths_file)
    
    print("\nГотово!")


if __name__ == "__main__":
    main()
