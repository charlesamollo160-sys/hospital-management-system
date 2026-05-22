#!/usr/bin/env python
"""
Quick Start Script for Hospital Management System
This script helps you set up and run the application
"""

import os
import sys
import subprocess
import platform

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*50)
    print(f"  {text}")
    print("="*50 + "\n")

def check_requirements():
    """Check if Python and MySQL are available"""
    print_header("Checking Requirements")
    
    # Check Python version
    python_version = sys.version_info
    print(f"✓ Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("✗ Python 3.8 or higher is required!")
        return False
    
    print("✓ Python version is compatible")
    return True

def install_dependencies():
    """Install Python dependencies"""
    print_header("Installing Dependencies")
    
    try:
        print("Installing packages from requirements.txt...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                       check=True)
        print("✓ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("✗ Failed to install dependencies")
        return False

def setup_env_file():
    """Setup .env file"""
    print_header("Setting up Environment Variables")
    
    if os.path.exists('.env'):
        print("✓ .env file already exists")
        return True
    
    if os.path.exists('.env.example'):
        import shutil
        shutil.copy('.env.example', '.env')
        print("✓ .env file created from .env.example")
        print("\nPlease edit .env file with your database credentials:")
        
        with open('.env', 'r') as f:
            for line in f:
                if not line.startswith('#') and '=' in line:
                    print(f"  - {line.strip()}")
        
        return True
    
    return False

def initialize_database():
    """Initialize database"""
    print_header("Initializing Database")
    
    print("Running database initialization...")
    try:
        subprocess.run([sys.executable, "cli.py", "init-db"], check=True)
        print("✓ Database initialized successfully!")
        return True
    except subprocess.CalledProcessError:
        print("✗ Database initialization failed")
        print("Make sure MySQL is running and .env credentials are correct")
        return False

def seed_database():
    """Seed database with sample data"""
    choice = input("Do you want to seed the database with sample data? (y/n): ").lower()
    
    if choice == 'y':
        print_header("Seeding Database")
        try:
            subprocess.run([sys.executable, "cli.py", "seed-db"], check=True)
            print("✓ Database seeded successfully!")
            return True
        except subprocess.CalledProcessError:
            print("✗ Database seeding failed")
            return False
    
    return True

def run_application():
    """Run the application"""
    print_header("Starting Application")
    
    print("Backend server is starting...")
    print("Access the application at: http://localhost:5000/frontend/login.html")
    print("Press Ctrl+C to stop the server\n")
    
    os.chdir('backend')
    try:
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n\nApplication stopped.")

def main():
    """Main setup function"""
    print_header("Hospital Management System - Setup")
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Setup environment
    if not setup_env_file():
        print("✗ Could not create .env file")
        sys.exit(1)
    
    # Initialize database
    if not initialize_database():
        print("\nNote: You can manually initialize the database later")
    
    # Seed database
    if not seed_database():
        print("\nNote: You can seed the database manually later")
    
    # Ask to run application
    run_now = input("\nDo you want to start the application now? (y/n): ").lower()
    
    if run_now == 'y':
        run_application()
    else:
        print_header("Setup Complete")
        print("To start the application later, run: python app.py")
        print("From the 'backend' directory:")
        print("  cd backend")
        print("  python app.py")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled.")
        sys.exit(0)
