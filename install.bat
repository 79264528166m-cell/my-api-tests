@echo off
echo ====================================
echo    УСТАНОВКА ПРОЕКТА
echo ====================================
echo.

echo Шаг 1: Проверяем Python...
python --version
if errorlevel 1 (
    echo ❌ Python не найден!
    echo Скачайте и установите Python с python.org
    pause
    exit /b
)

echo ✅ Python найден
echo.

echo Шаг 2: Создаем виртуальное окружение...
python -m venv venv
if errorlevel 1 (
    echo ❌ Ошибка создания виртуального окружения
    pause
    exit /b
)
echo ✅ Окружение создано
echo.

echo Шаг 3: Устанавливаем пакеты...
call venv\Scripts\pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Ошибка установки пакетов
    pause
    exit /b
)
echo ✅ Пакеты установлены
echo.

echo ====================================
echo ✅ УСТАНОВКА УСПЕШНО ЗАВЕРШЕНА!
echo ====================================
echo.
echo Теперь запустите run_tests.bat
echo.
pause