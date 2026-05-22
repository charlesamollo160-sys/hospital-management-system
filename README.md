# Hospital Management System

A comprehensive hospital management system built with Python Flask, SQLAlchemy, and MySQL.

## Features

### Core Modules
- **Patient Management**: Register patients, maintain medical records, track patient history
- **Doctor Management**: Manage doctor profiles, specializations, schedules
- **Appointment System**: Book, reschedule, and cancel appointments
- **Billing & Invoicing**: Generate bills, track payments, manage invoices
- **Pharmacy Management**: Manage medicines, prescriptions, inventory
- **Staff Management**: Employee records, departments, salaries
- **Inventory Management**: Track medical supplies, equipment
- **Lab Tests**: Manage lab tests, results, and reports
- **Ward Management**: Bed allocation, occupancy tracking
- **Reports & Analytics**: Generate various reports and statistics

## System Requirements

- Python 3.8+
- MySQL 5.7+
- pip (Python package manager)

## Installation

### 1. Clone/Setup Project
```bash
cd "c:\Users\CHARLES\Desktop\hospital management system"
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Database
- Create a MySQL database:
```sql
CREATE DATABASE hospital_management;
```
- Copy `.env.example` to `.env` and update with your MySQL credentials
```bash
copy .env.example .env
```

### 5. Initialize Database Schema
```bash
cd backend
python manage.py init-db
```

### 6. Run the Application
```bash
python app.py
```

The system will be accessible at: `http://localhost:5000`

## Project Structure

```
hospital-management-system/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── config.py           # Configuration settings
│   ├── models/             # Database models
│   ├── routes/             # API endpoints
│   ├── services/           # Business logic
│   ├── utils/              # Utility functions
│   ├── migrations/         # Database migrations
│   └── manage.py           # Management commands
├── frontend/
│   ├── index.html          # Main dashboard
│   ├── css/                # Stylesheets
│   ├── js/                 # JavaScript files
│   └── pages/              # HTML pages
├── database/
│   ├── schema.sql          # Database schema
│   └── sample_data.sql     # Sample data
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
└── README.md              # This file
```

## API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - User registration
- `POST /api/auth/logout` - User logout

### Patients
- `GET /api/patients` - List all patients
- `POST /api/patients` - Create new patient
- `GET /api/patients/<id>` - Get patient details
- `PUT /api/patients/<id>` - Update patient
- `DELETE /api/patients/<id>` - Delete patient

### Doctors
- `GET /api/doctors` - List all doctors
- `POST /api/doctors` - Create new doctor
- `GET /api/doctors/<id>` - Get doctor details
- `PUT /api/doctors/<id>` - Update doctor

### Appointments
- `GET /api/appointments` - List appointments
- `POST /api/appointments` - Create appointment
- `PUT /api/appointments/<id>` - Update appointment
- `DELETE /api/appointments/<id>` - Cancel appointment

### Billing
- `GET /api/bills` - List all bills
- `POST /api/bills` - Create bill
- `GET /api/bills/<id>` - Get bill details

### Pharmacy
- `GET /api/medicines` - List medicines
- `POST /api/medicines` - Add medicine
- `GET /api/prescriptions` - List prescriptions
- `POST /api/prescriptions` - Create prescription

### Lab Tests
- `GET /api/lab-tests` - List lab tests
- `POST /api/lab-tests` - Create lab test
- `PUT /api/lab-tests/<id>` - Update test results

### Staff
- `GET /api/staff` - List staff members
- `POST /api/staff` - Add staff member
- `PUT /api/staff/<id>` - Update staff

## Database Schema

The system uses MySQL with the following main tables:
- users
- patients
- doctors
- appointments
- prescriptions
- medicines
- bills
- lab_tests
- staff
- departments
- wards
- inventory
- medical_records

## Contributing

This is a hospital management system template. Modify and extend as per your requirements.

## License

Private - All rights reserved
