from app.database import SessionLocal
from app.models import User

def create_test_users():
    db = SessionLocal()
    try:
        if db.query(User).count() > 0:
            print("База уже содержит пользователей")
            return
        users = [
            User(email="admin@unimarket.com", username="admin", password_hash="hash1", is_admin=True),
            User(email="student@unimarket.com", username="student", password_hash="hash2")
        ]
        db.add_all(users)
        db.commit()
        print(f"Создано {len(users)} пользователей")
    finally:
        db.close()

if __name__ == "__main__":
    create_test_users()