# Проект: Подключение к реляционной базе данных (лабораторная)

Инструкция для запуска локально (Windows):

1. Создать виртуальное окружение и активировать его:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2. Установить зависимости:

```powershell
pip install -r requirements.txt
```

3. Инициализировать БД и добавить примеры:

```powershell
python init_db.py
python add_examples.py
```

4. Запустить Flask-приложение:

```powershell
python app.py
```

Теперь в браузере открыть `http://127.0.0.1:5000/examples` для просмотра добавленных объектов.
