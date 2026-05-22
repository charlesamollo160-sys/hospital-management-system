# Hospital Management System - Quick Start Guide

## 🚀 Quick Start (5 minutes)

### Prerequisites
- Python 3.8+
- MySQL 5.7+

### Step 1: Install Dependencies (1 min)

Open Command Prompt and navigate to the project:

```bash
cd "c:\Users\CHARLES\Desktop\hospital management system"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Setup Database (2 min)

1. Open MySQL Command Line:
```bash
mysql -u root -p
```

2. Create database:
```sql
CREATE DATABASE hospital_management;
USE hospital_management;
```

3. Import schema:
```bash
mysql -u root -p hospital_management < database/schema.sql
```

### Step 3: Configure Environment (1 min)

Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

Edit `.env` and update database credentials:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=hospital_management
```

### Step 4: Run Application (1 min)

Start the backend:
```bash
cd backend
python app.py
```

Access the system:
- **Frontend:** http://localhost:5000/frontend/login.html
- **Demo Login:** Username: `admin` | Password: `admin123` (after seeding)

---

## 📊 Dashboard Features

### Patient Management
- Register new patients
- View patient records
- Update patient information
- Track medical history

### Doctor Management
- Add doctors with specializations
- Manage doctor schedules
- Track consultation fees

### Appointment System
- Schedule appointments
- View appointment list
- Manage appointment status

### Billing System
- Create patient bills
- Track payments
- Monitor pending amounts

### Pharmacy
- Manage medicine inventory
- Create prescriptions
- Track medicine stock

---

## 🗂️ Project Structure

```
hospital-management-system/
├── backend/                  # Python Flask API
│   ├── app.py               # Main application
│   ├── config.py            # Configuration
│   ├── models/              # Database models
│   ├── routes/              # API endpoints
│   │   ├── auth.py
│   │   ├── patients.py
│   │   ├── doctors.py
│   │   ├── appointments.py
│   │   ├── billing.py
│   │   └── pharmacy.py
│   ├── utils/               # Helper functions
│   └── manage.py            # DB management
├── frontend/                # Web Interface
│   ├── index.html           # Dashboard
│   ├── login.html           # Login page
│   ├── css/                 # Styles
│   ├── js/                  # Scripts
│   └── nginx.conf           # Server config
├── database/                # SQL files
│   ├── schema.sql           # Table definitions
│   └── sample_data.sql      # Sample data
├── requirements.txt         # Python packages
├── .env.example            # Config template
├── setup.py                # Setup script
├── cli.py                  # CLI commands
├── docker-compose.yml      # Docker config
└── README.md               # Full documentation
```

---

## 📡 API Endpoints Summary

### Authentication
```
POST   /api/auth/register     - Register user
POST   /api/auth/login        - Login user
POST   /api/auth/verify       - Verify token
```

### Patients
```
GET    /api/patients          - List patients
GET    /api/patients/<id>     - Get patient details
POST   /api/patients          - Create patient
PUT    /api/patients/<id>     - Update patient
DELETE /api/patients/<id>     - Delete patient
```

### Doctors
```
GET    /api/doctors           - List doctors
GET    /api/doctors/<id>      - Get doctor details
POST   /api/doctors           - Create doctor
PUT    /api/doctors/<id>      - Update doctor
DELETE /api/doctors/<id>      - Delete doctor
```

### Appointments
```
GET    /api/appointments      - List appointments
GET    /api/appointments/<id> - Get appointment details
POST   /api/appointments      - Create appointment
PUT    /api/appointments/<id> - Update appointment
DELETE /api/appointments/<id> - Cancel appointment
```

### Billing
```
GET    /api/bills             - List bills
GET    /api/bills/<id>        - Get bill details
POST   /api/bills             - Create bill
POST   /api/bills/<id>/pay    - Record payment
DELETE /api/bills/<id>        - Delete bill
```

### Pharmacy
```
GET    /api/pharmacy/medicines              - List medicines
POST   /api/pharmacy/medicines              - Add medicine
PUT    /api/pharmacy/medicines/<id>        - Update medicine
DELETE /api/pharmacy/medicines/<id>        - Delete medicine
GET    /api/pharmacy/prescriptions          - List prescriptions
GET    /api/pharmacy/prescriptions/<id>    - Get prescription
POST   /api/pharmacy/prescriptions          - Create prescription
PUT    /api/pharmacy/prescriptions/<id>    - Update prescription
DELETE /api/pharmacy/prescriptions/<id>    - Delete prescription
```

---

## ✨ Features Included

✅ **Fully Implemented**
- User Authentication (JWT)
- Patient Management
- Doctor Management
- Appointment Scheduling
- Billing & Payment Tracking
- Pharmacy Management
- Medicine Prescriptions
- Responsive UI Dashboard

📋 **Ready to Implement**
- Lab Tests & Results
- Staff Management
- Ward/Room Management
- Medical Records
- Advanced Reports
- Email Notifications
- SMS Alerts
- File Uploads

---

## 🔧 Useful Commands

### Initialize Database
```bash
python cli.py init-db
```

### Seed Sample Data
```bash
python cli.py seed-db
```

### Run Development Server
```bash
cd backend
python app.py
```

### Use Docker (Alternative)
```bash
docker-compose up
```

---

## 🐛 Troubleshooting

### Issue: "MySQL connection failed"
- Ensure MySQL is running
- Check credentials in .env
- Verify database exists

### Issue: "Port 5000 already in use"
- Change SERVER_PORT in .env
- Or kill process using port 5000

### Issue: "CORS errors"
- Check backend is running
- Verify Flask-CORS is installed

### Issue: "Token invalid"
- Clear browser cache: `Ctrl+Shift+Delete`
- Clear localStorage: `localStorage.clear()` in console
- Login again

---

## 📚 Documentation Files

- **README.md** - Full project documentation
- **SETUP.md** - Detailed setup instructions
- **QUICKSTART.md** - This file
- **requirements.txt** - Python dependencies

---

## 💡 Tips

1. **Use the demo account** to test the system
2. **Check browser console** for API errors
3. **Look at sample_data.sql** for example data structure
4. **Modify models** to add custom fields
5. **Extend routes** for additional functionality

---

## 🎓 Next Steps

1. **Customize** for your hospital's needs
2. **Add more features** from the implementation list
3. **Deploy** to production (AWS, Heroku, Azure)
4. **Setup HTTPS** with SSL certificates
5. **Configure backups** for the database

---

## 📞 Support

For detailed documentation, see:
- `README.md` - Full documentation
- `SETUP.md` - Complete setup guide
- Database schema - `database/schema.sql`
- Sample data - `database/sample_data.sql`

Happy coding! 🚀
