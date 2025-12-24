from models import SessionLocal, Example

def add_examples():
    session = SessionLocal()
    examples = [
        Example(title='Пример 1: Подключение', description='Тестовый пример: проверка подключения и создания таблицы.'),
        Example(title='Пример 2: Вставка данных', description='Проверка вставки и чтения записей из БД.'),
        Example(title='Пример 3: CRUD', description='Пример для проверки операций Create/Read/Update/Delete.')
    ]
    session.add_all(examples)
    session.commit()
    session.close()
    print('Added 3 example records to example.db')

if __name__ == '__main__':
    add_examples()
