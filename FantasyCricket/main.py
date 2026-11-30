"""
Main Entry Point for Fantasy Cricket Application.
Initializes QApplication, prepares SQLite database, and launches MainWindow.
"""

import sys
import os
from PyQt5.QtWidgets import QApplication

from fantasy_cricket import FantasyCricketApp
import database


def main():
    try:
        database.create_database()
    except Exception as err:
        print(f"Database initialization warning: {err}")

    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    window = FantasyCricketApp()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
