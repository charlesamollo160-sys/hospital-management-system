# Hospital Management System - Setup Guide

## Prerequisites

- Windows OS (or Linux/Mac)
- Python 3.8 or higher
- MySQL 5.7 or higher
- pip (Python package manager)

## Installation Steps

### Step 1: Create MySQL Database

1. Open MySQL Command Line or MySQL Workbench
2. Run the following command to create the database:

```sql
CREATE DATABASE hospital_management;
USE hospital_management;
```

3. Import the schema file:
```bash
mysql -u root -p hospital_management < database/schema.sql
```

4. (Optional) Import sample data:
```bash
mysql -u root -p hospital_management < database/sample_data.sql
```

### Step 2: Setup Python Environment

1. Open Command Prompt/PowerShell and navigate to the project folder:
```bash
cd "c:\Users\CHARLES\Desktop\hospital management system"
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

4. Install required packages:
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables

1. Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

2. Edit `.env` file and update with your MySQL credentials:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=hospital_management
DB_PORT=3306
SECRET_KEY=your_secret_key_here
JWT_SECRET_KEY=your_jwt_secret_key_here
```

### Step 4: Run the Application

1. Start the backend server:
```bash
cd backend
python app.py
```

The server will start at: `http://localhost:5000`

2. Open another terminal and navigate to the frontend directory:
```bash
cd frontend
```

3. Open a web browser and go to: `http://localhost:5000/frontend/login.html`

Or if serving frontend separately, open `index.html` directly.

## Default Login Credentials

After importing sample data:
- **Username:** admin
- **Password:** (set your password in sample_data.sql)

Or register a new user through the API.

## Database Schema

The system includes the following main tables:

- **users** - User accounts and authentication
- **patients** - Patient information
- **doctors** - Doctor profiles
- **appointments** - Appointment scheduling
- **prescriptions** - Medicine prescriptions
- **medicines** - Medicine inventory
- **bills** - Patient billing
- **lab_tests** - Laboratory test records
- **staff** - Hospital staff
- **medical_records** - Patient medical history
- **wards** - Ward/Room management
- **departments** - Hospital departments
- **inventory** - Medical supplies inventory

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `POST /api/auth/verify` - Verify token

### Patients
- `GET /api/patients` - List all patients
- `GET /api/patients/<id>` - Get patient details
- `POST /api/patients` - Create new patient
- `PUT /api/patients/<id>` - Update patient
- `DELETE /api/patients/<id>` - Delete patient

### Doctors
- `GET /api/doctors` - List all doctors
- `GET /api/doctors/<id>` - Get doctor details
- `POST /api/doctors` - Create new doctor
- `PUT /api/doctors/<id>` - Update doctor
- `DELETE /api/doctors/<id>` - Delete doctor

### Appointments
- `GET /api/appointments` - List all appointments
- `GET /api/appointments/<id>` - Get appointment details
- `POST /api/appointments` - Create appointment
- `PUT /api/appointments/<id>` - Update appointment
- `DELETE /api/appointments/<id>` - Cancel appointment

### Billing
- `GET /api/bills` - List all bills
- `GET /api/bills/<id>` - Get bill details
- `POST /api/bills` - Create new bill
- `POST /api/bills/<id>/pay` - Record payment
- `DELETE /api/bills/<id>` - Delete bill

## Features

### Core Modules Implemented
- ✅ User Authentication & Authorization
- ✅ Patient Management
- ✅ Doctor Management
- ✅ Appointment Scheduling
- ✅ Billing & Invoicing
- ✅ Database Models

### Features to Implement
- 📋 Pharmacy Management
- 📋 Lab Tests
- 📋 Staff Management
- 📋 Ward Management
- 📋 Reports & Analytics
- 📋 Medical Records
- 📋 File Upload (for documents/reports)
- 📋 Email Notifications
- 📋 SMS Notifications
- 📋 Advanced Search & Filtering

## Troubleshooting

### MySQL Connection Error
- Ensure MySQL is running
- Check DB_HOST, DB_USER, DB_PASSWORD in .env
- Verify database exists

### Port Already in Use
- Change SERVER_PORT in .env
- Or stop other services using port 5000

### CORS Errors
- Ensure Flask-CORS is installed
- Check that backend is running

### Token Invalid
- Clear localStorage in browser: `localStorage.clear()`
- Login again with valid credentials

## Project Structure

```
hospital-management-system/
├── backend/
│   ├── app.py                 # Main Flask app
│   ├── config.py              # Configuration
│   ├── models/                # Database models
│   ├── routes/                # API endpoints
│   │   ├── auth.py
│   │   ├── patients.py
│   │   ├── doctors.py
│   │   ├── appointments.py
│   │   └── billing.py
│   ├── services/              # Business logic
│   ├── utils/                 # Utility functions
│   └── __init__.py
├── frontend/
│   ├── index.html             # Main dashboard
│   ├── login.html             # Login page
│   ├── css/
│   │   ├── style.css
│   │   └── dashboard.css
│   ├── js/
│   │   ├── api.js             # API client
│   │   └── app.js             # Frontend logic
│   └── pages/
├── database/
│   ├── schema.sql             # Database schema
│   └── sample_data.sql        # Sample data
├── requirements.txt           # Python dependencies
├── .env.example               # Environment template
└── README.md                  # Documentation
```

## Next Steps

1. **Customize** the system for your hospital's specific needs
2. **Add more features** like advanced reporting, notifications, etc.
3. **Deploy** to a production server (AWS, Heroku, etc.)
4. **Configure** SSL/HTTPS for security
5. **Setup** automated backups for the database

## Support

For issues or questions, refer to the README.md file or check the Flask and SQLAlchemy documentation.
