"""
CLI management commands for the Hospital Management System
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app import create_app
from backend.manage import init_db, seed_db, drop_db

def main():
    """Main CLI handler"""
    app = create_app()
    
    if len(sys.argv) < 2:
        print("Usage: python manage.py [command]")
        print("\nAvailable commands:")
        print("  init-db    - Initialize database")
        print("  seed-db    - Seed database with sample data")
        print("  drop-db    - Drop all tables")
        return
    
    command = sys.argv[1]
    
    if command == 'init-db':
        init_db(app)
    elif command == 'seed-db':
        seed_db(app)
    elif command == 'drop-db':
        drop_db(app)
    else:
        print(f"Unknown command: {command}")
        print("\nAvailable commands:")
        print("  init-db    - Initialize database")
        print("  seed-db    - Seed database with sample data")
        print("  drop-db    - Drop all tables")

if __name__ == '__main__':
    main()
