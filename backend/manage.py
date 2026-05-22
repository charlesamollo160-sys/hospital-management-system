"""
Database initialization and management utilities
"""
import os
from backend.models import db, User
from backend.utils import hash_password

def init_db(app):
    """Initialize database"""
    with app.app_context():
        db.create_all()
        print("Database tables created successfully!")

def seed_db(app):
    """Seed database with sample data"""
    with app.app_context():
        # Check if admin user exists
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@hospital.com',
                password=hash_password('admin123'),
                role='admin',
                full_name='Administrator'
            )
            db.session.add(admin)
            db.session.commit()
            print("Admin user created successfully!")
        else:
            print("Admin user already exists!")

def drop_db(app):
    """Drop all tables"""
    with app.app_context():
        response = input("Are you sure? This will delete all data. Type 'yes' to confirm: ")
        if response.lower() == 'yes':
            db.drop_all()
            print("All tables dropped successfully!")
        else:
            print("Operation cancelled!")
