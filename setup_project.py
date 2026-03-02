@echo off
echo Установка проекта...
python -m venv venv
call venv\Scripts\pip install -r requirements.txt
echo Готово!
pause   <---- вот эта строчка в конце