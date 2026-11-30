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
    """Main execution routine."""
    # Initialize SQLite database and populate tables if needed
    try:
        database.create_database()
    except Exception as err:
        print(f"Database initialization warning: {err}")

    # Launch PyQt5 Application
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle("Fusion")
    
    window = FantasyCricketApp()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
