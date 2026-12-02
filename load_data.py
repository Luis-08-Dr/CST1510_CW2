import bcrypt
from pathlib import Path
import sqlite3
 
 
 
USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"
 
DB_PATH = Path(__file__).parent / "DATA" / "app.db"
 
def hash_password(password):
    password_bytes = password.encode('utf-8')
    generate_salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, generate_salt)
    return hashed.decode('utf-8')


def connect_db(PATH):
    conn = sqlite3.connect(PATH)
    return conn

def create_user_table(conn):
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS USERS
                        (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT , password_hash TEXT)''')
    conn.commit()

def add_user(conn, user_name, hash_p):
    coursor = conn.cursor()
    coursor.execute("INSERT into USERS (usernmae, password_hash) VALUES (?,?)",(user_name, hash_p))
    conn.commit()


 
def register_user(conn, username, password):
    hash_p = hash_password(password)
    add_user(conn, username, hash_p)
    print(f"User '{username}' registered successfully.")

""" 
if __name__== "__main__":
    while True:
        choice = input("Enter: (1) Register a new user or (2) Login: or (3) Exit: ")
        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            register_user(username, password)
        elif choice == "2":
            pass
            registered_username = input("Enter the username")
            registered_password = input("Enter the password: ")
        elif choice == "3":
            print("Exiting the program.")
            break
""" 
if __name__=="__main__":
    conn = connect_db(DB_PATH)
    register_user(conn, "Luis9735", "Milton9735")
    register_user(conn, "Puskas", "London123")

    coursor = conn.cursor()
    print(coursor.execute("SELECT * from users").fetchall())
   


