input_file = 'input603.txt'

try:
    
    with open(input_file, 'r') as f:
        text = f.read()

    words = text.split()

    unique_words = set(words)

    print(len(unique_words))

except FileNotFoundError:
    print(f"Помилка: Файл '{input_file}' не знайдено.")