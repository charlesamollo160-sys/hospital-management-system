from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    """User model for authentication"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), default='user')  # admin, doctor, receptionist, patient
    full_name = db.Column(db.String(200))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<User {self.username}>'

class Patient(db.Model):
    """Patient model"""
    __tablename__ = 'patients'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    gender = db.Column(db.String(10), nullable=False)  # Male, Female, Other
    blood_group = db.Column(db.String(5))
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    city = db.Column(db.String(100))
    state = db.Column(db.String(100))
    zip_code = db.Column(db.String(10))
    emergency_contact = db.Column(db.String(100))
    emergency_phone = db.Column(db.String(20))
    allergies = db.Column(db.Text)
    medical_history = db.Column(db.Text)
    insurance_provider = db.Column(db.String(200))
    insurance_id = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = db.relationship('User', backref='patient')
    
    def __repr__(self):
        return f'<Patient {self.first_name} {self.last_name}>'

class Doctor(db.Model):
    """Doctor model"""
    __tablename__ = 'doctors'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    license_number = db.Column(db.String(100), unique=True)
    phone = db.Column(db.String(20))
    office_hours = db.Column(db.String(200))
    experience_years = db.Column(db.Integer)
    consultation_fee = db.Column(db.Numeric(10, 2), default=0.00)
    is_available = db.Column(db.Boolean, default=True)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = db.relationship('User', backref='doctor')
    department = db.relationship('Department', backref='doctors')
    
    def __repr__(self):
        return f'<Doctor {self.first_name} {self.last_name}>'

class Department(db.Model):
    """Department model"""
    __tablename__ = 'departments'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    head_id = db.Column(db.Integer)
    phone = db.Column(db.String(20))
    location = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Department {self.name}>'

class Appointment(db.Model):
    """Appointment model"""
    __tablename__ = 'appointments'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    appointment_date = db.Column(db.DateTime, nullable=False)
    appointment_time = db.Column(db.String(10), nullable=False)
    reason = db.Column(db.Text)
    status = db.Column(db.String(20), default='scheduled')  # scheduled, completed, cancelled, no-show
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    patient = db.relationship('Patient', backref='appointments')
    doctor = db.relationship('Doctor', backref='appointments')
    
    def __repr__(self):
        return f'<Appointment {self.patient_id} - {self.doctor_id}>'

class MedicalRecord(db.Model):
    """Medical Record model"""
    __tablename__ = 'medical_records'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'))
    visit_date = db.Column(db.DateTime, default=datetime.utcnow)
    diagnosis = db.Column(db.Text)
    symptoms = db.Column(db.Text)
    treatment = db.Column(db.Text)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    patient = db.relationship('Patient', backref='medical_records')
    doctor = db.relationship('Doctor', backref='medical_records')
    
    def __repr__(self):
        return f'<MedicalRecord {self.patient_id}>'

class Prescription(db.Model):
    """Prescription model"""
    __tablename__ = 'prescriptions'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    prescription_date = db.Column(db.DateTime, default=datetime.utcnow)
    medicine_id = db.Column(db.Integer, db.ForeignKey('medicines.id'), nullable=False)
    dosage = db.Column(db.String(100), nullable=False)
    frequency = db.Column(db.String(50), nullable=False)  # Once daily, twice daily, etc.
    duration_days = db.Column(db.Integer)
    instructions = db.Column(db.Text)
    status = db.Column(db.String(20), default='active')
    
    patient = db.relationship('Patient', backref='prescriptions')
    doctor = db.relationship('Doctor', backref='prescriptions')
    medicine = db.relationship('Medicine', backref='prescriptions')
    
    def __repr__(self):
        return f'<Prescription {self.patient_id}>'

class Medicine(db.Model):
    """Medicine model"""
    __tablename__ = 'medicines'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    generic_name = db.Column(db.String(200))
    manufacturer = db.Column(db.String(200))
    category = db.Column(db.String(100))
    strength = db.Column(db.String(50))
    unit = db.Column(db.String(20))
    price = db.Column(db.Numeric(10, 2), default=0.00)
    quantity_in_stock = db.Column(db.Integer, default=0)
    expiry_date = db.Column(db.Date)
    side_effects = db.Column(db.Text)
    contraindications = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Medicine {self.name}>'

class Bill(db.Model):
    """Bill/Invoice model"""
    __tablename__ = 'bills'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    bill_date = db.Column(db.DateTime, default=datetime.utcnow)
    service_date = db.Column(db.Date)
    total_amount = db.Column(db.Numeric(12, 2), default=0.00)
    paid_amount = db.Column(db.Numeric(12, 2), default=0.00)
    pending_amount = db.Column(db.Numeric(12, 2), default=0.00)
    status = db.Column(db.String(20), default='pending')  # pending, paid, partial
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    patient = db.relationship('Patient', backref='bills')
    
    def __repr__(self):
        return f'<Bill {self.id}>'

class LabTest(db.Model):
    """Lab Test model"""
    __tablename__ = 'lab_tests'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'))
    test_name = db.Column(db.String(200), nullable=False)
    test_date = db.Column(db.DateTime, default=datetime.utcnow)
    result_date = db.Column(db.DateTime)
    normal_range = db.Column(db.String(100))
    result_value = db.Column(db.String(100))
    status = db.Column(db.String(20), default='pending')  # pending, completed, abnormal
    notes = db.Column(db.Text)
    
    patient = db.relationship('Patient', backref='lab_tests')
    doctor = db.relationship('Doctor', backref='lab_tests')
    
    def __repr__(self):
        return f'<LabTest {self.test_name}>'

class Staff(db.Model):
    """Staff model"""
    __tablename__ = 'staff'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    position = db.Column(db.String(100), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    date_of_birth = db.Column(db.Date)
    date_hired = db.Column(db.Date, default=datetime.utcnow)
    salary = db.Column(db.Numeric(10, 2), default=0.00)
    status = db.Column(db.String(20), default='active')  # active, inactive, on_leave
    
    user = db.relationship('User', backref='staff')
    department = db.relationship('Department', backref='staff')
    
    def __repr__(self):
        return f'<Staff {self.first_name} {self.last_name}>'

class Ward(db.Model):
    """Ward/Room model"""
    __tablename__ = 'wards'
    
    id = db.Column(db.Integer, primary_key=True)
    ward_number = db.Column(db.String(50), unique=True, nullable=False)
    ward_type = db.Column(db.String(100))  # General, Private, ICU, etc.
    total_beds = db.Column(db.Integer, default=1)
    available_beds = db.Column(db.Integer, default=1)
    floor = db.Column(db.Integer)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    
    department = db.relationship('Department', backref='wards')
    
    def __repr__(self):
        return f'<Ward {self.ward_number}>'

class Inventory(db.Model):
    """Inventory/Stock model"""
    __tablename__ = 'inventory'
    
    id = db.Column(db.Integer, primary_key=True)
    item_name = db.Column(db.String(200), nullable=False)
    item_type = db.Column(db.String(100))  # Medical supplies, Equipment, etc.
    quantity = db.Column(db.Integer, default=0)
    unit = db.Column(db.String(20))
    unit_price = db.Column(db.Numeric(10, 2), default=0.00)
    reorder_level = db.Column(db.Integer, default=10)
    supplier = db.Column(db.String(200))
    last_restock_date = db.Column(db.DateTime)
    expiry_date = db.Column(db.Date)
    
    def __repr__(self):
        return f'<Inventory {self.item_name}>'
