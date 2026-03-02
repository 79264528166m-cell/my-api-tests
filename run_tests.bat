@echo off
echo ====================================
echo    ЗАПУСК API ТЕСТОВ
echo ====================================
echo.

echo Активирую виртуальное окружение...
call venv\Scripts\activate

echo Запускаю тесты...
echo.

pytest test_cases\ -v

echo.
echo ====================================
echo ТЕСТЫ ЗАВЕРШЕНЫ
echo ====================================
echo.
pause