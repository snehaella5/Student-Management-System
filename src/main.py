# main.py
from .db import initialize_db
from .ui import main_menu

def run():
    initialize_db()
    main_menu()

if __name__ == "__main__":
    run()
