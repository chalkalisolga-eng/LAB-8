import random

filename = 'input03.txt'

try:
    with open(filename, 'r') as f:
        lines = f.read().splitlines()

    if lines:
        random_language = random.choice(lines)
        print(random_language)
    else:
        print("Файл порожній!")

except FileNotFoundError:
    print(f"Помилка: Файл '{filename}' не знайдено. Перевірте, чи ви його створили.")