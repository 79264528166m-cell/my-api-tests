import os
import subprocess
import sys

print("="*50)
print("УСТАНОВКА ПРОЕКТА")
print("="*50)

# Создаем виртуальное окружение
print("\n1. Создаю виртуальное окружение...")
subprocess.run([sys.executable, "-m", "venv", "venv"])

# Устанавливаем пакеты
print("\n2. Устанавливаю пакеты...")
pip_path = os.path.join("venv", "Scripts", "pip")
subprocess.run([pip_path, "install", "-r", "requirements.txt"])

print("\n" + "="*50)
print("✅ УСТАНОВКА ЗАВЕРШЕНА!")
print("="*50)
input("\nНажмите Enter для выхода...")  # Эта строчка не даст окну закрыться