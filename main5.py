import random

# 1. Комп'ютер загадує число (наприклад, від 1 до 100)
secret_number = random.randint(1, 100)

print("Комп'ютер загадав число від 1 до 100. Спробуйте відгадати!")

# 2. Запускаємо "нескінченний" цикл, поки не вгадаємо
while True:
    try:
        # Програма запитує число у користувача
        # end='' робить так, щоб курсор не перестрибував на новий рядок (для краси)
        print("Guess the number: ", end='') 
        user_input = input()
        
        # Перетворюємо введене на число
        guess = int(user_input)

        # 3. Перевіряємо число
        if guess < secret_number:
            print("My number is more") # Загадане число більше, ніж ваше
        elif guess > secret_number:
            print("My number is less") # Загадане число менше, ніж ваше
        else:
            print("Congratulations! Number guessed!") # Вгадали!
            break # Зупиняємо цикл

    except ValueError:
        print("Будь ласка, введіть ціле число!")