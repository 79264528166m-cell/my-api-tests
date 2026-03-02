@echo off
echo ====================================
echo    ЗАПУСК ТЕСТОВ
echo ====================================
echo.

cd /d C:\Projects\my-api-tests
venv\Scripts\python -m pytest test_cases\ -v

echo.
echo ====================================
echo ГОТОВО!
echo ====================================
pause