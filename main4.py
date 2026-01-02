from datetime import date

input_file = 'input4.txt'
output_file = 'output.txt'

try:
    with open(input_file, 'r') as f:
        lines = f.read().split()
        
    if len(lines) < 6:
        print("Помилка: У файлі має бути 6 чисел (рік, місяць, день для двох дат).")
    else:
        y1, m1, d1 = int(lines[0]), int(lines[1]), int(lines[2])
        y2, m2, d2 = int(lines[3]), int(lines[4]), int(lines[5])
        date1 = date(y1, m1, d1)
        date2 = date(y2, m2, d2)
        delta = date2 - date1
        result = delta.days

        print(f"Різниця між датами: {result} днів.")
        with open(output_file, 'w') as f_out:
            f_out.write(str(result))

except FileNotFoundError:
    print(f"Помилка: Файл '{input_file}' не знайдено.")
except ValueError:
    print("Помилка: Перевірте дані у файлі (мають бути лише цілі числа).")