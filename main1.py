import math

input_file = 'input3.txt'
output_file = 'output3.txt'

try:
    
    with open(input_file, 'r') as f:
        data = f.read().strip() 
        n = int(data)          

    
    fact_result = math.factorial(n)

    with open(output_file, 'w') as f:
        f.write(str(fact_result)) 

    print(f"Обчислення завершено! Результат для числа {n} записано у файл '{output_file}'.")

except FileNotFoundError:
    print(f"Помилка: Файл '{input_file}' не знайдено. Створіть його та запишіть туди число.")
except ValueError:
    print("Помилка: У файлі має бути ціле число.")