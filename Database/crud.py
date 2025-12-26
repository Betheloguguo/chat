from .conn import SESSION
from .Base import CLient

def Get_details(first_name: str,
                last_name: str,
                age: int,
                phone: int):
    db = SESSION()
    try:
        user = CLient(first_name, last_name, age, phone)
        db.add(user)
        db.commit()
        db.refresh(user)
    finally:
        db.close()