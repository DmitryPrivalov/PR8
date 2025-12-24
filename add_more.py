from models import SessionLocal, Example

def add_more():
    session = SessionLocal()
    extras = [
        Example(title='Доп. пример A: Проверка поиска', description='Дополнительная запись для тестирования поиска.'),
        Example(title='Доп. пример B: Тест удаления', description='Ещё одна запись для проверки удаления через API.')
    ]
    session.add_all(extras)
    session.commit()
    session.close()
    print('Added 2 additional examples')

if __name__ == '__main__':
    add_more()
