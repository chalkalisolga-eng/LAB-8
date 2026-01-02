import os

# Отримуємо повний (абсолютний) шлях до поточного файлу
file_path = os.path.abspath(__file__)

print(file_path)