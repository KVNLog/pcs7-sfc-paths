@echo off
chcp 65001 >nul
setlocal

REM Переходим в директорию скрипта
cd /d "%~dp0"

REM Проверяем наличие Python
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Python не найден! Установите Python и добавьте его в PATH.
    pause
    exit /b 1
)

REM Создаём виртуальное окружение если его нет
if not exist "venv" (
    echo Создание виртуального окружения...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo Ошибка при создании виртуального окружения!
        pause
        exit /b 1
    )
    echo Виртуальное окружение создано.
)

REM Активируем виртуальное окружение
call venv\Scripts\activate.bat

REM Устанавливаем зависимости если есть requirements.txt
if exist "requirements.txt" (
    echo Установка зависимостей...
    pip install -r requirements.txt -q
)

REM Запускаем скрипт
echo.
python extract_variables.py

REM Деактивируем виртуальное окружение
deactivate

echo.
pause
