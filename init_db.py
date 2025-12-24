from models import Base, engine

def init_db():
    Base.metadata.create_all(engine)
    print('Initialized database and created tables (example.db)')

if __name__ == '__main__':
    init_db()
