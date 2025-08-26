import sqlite3
from tkinter import messagebox
from models import *
from utils import check_password
import hashlib

conn: sqlite3.Connection = sqlite3.connect('fitness_app.db')
c: sqlite3.Cursor = conn.cursor()


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def register_user(user: Users) -> bool:

    if not check_password(user.password):
        messagebox.showerror("Nieprawidłowy format hasła", "Hasło powinno być conajmniej 8 znakowe oraz powinno zawierać 1 wielką literę, 1 liczbę oraz 1 symbol")
        return False

    hashed_password: str = hash_password(user.password)

    try:
        c.execute("INSERT INTO users (username, email, password, created_at, updated_at) VALUES (?, ?, ?, ?, ?)", [user.username, user.email, hashed_password, datetime.now(), datetime.now()])
        conn.commit()
        print("Użytkownik zarejestrowany!")
        return True
    except sqlite3.IntegrityError:
        print("Użytkownik już istnieje w bazie!")
        return False


def login_user(user: Users) -> CurrentUser | None:

    hashed_password: str = hash_password(user.password)

    c.execute("SELECT id, username, email FROM users WHERE email = ? AND password = ?", [user.email, hashed_password])
    result = c.fetchone()

    if result:
        print(f"Pomyślnie zalogowano {result[1]}!")

        return CurrentUser(id=result[0], username=result[1], email=result[2])
    else:
        print("Błędny adres email lub hasło!")
        return None



def insert_measurements_data(measurements: Measurement):
    pass

def insert_food_data(food: Food):
    pass

