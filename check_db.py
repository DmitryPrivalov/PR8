from models import SessionLocal, Example

def main():
    session = SessionLocal()
    items = session.query(Example).all()
    print('Count =', len(items))
    for i in items:
        print(i.id, '-', i.title)
    session.close()

if __name__ == '__main__':
    main()
