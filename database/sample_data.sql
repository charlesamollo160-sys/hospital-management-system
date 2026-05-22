-- Sample Data for Hospital Management System

-- Insert sample departments
INSERT INTO departments (name, description, phone, location) VALUES
('Cardiology', 'Heart and cardiovascular diseases', '555-0101', 'Building A, Floor 3'),
('Neurology', 'Brain and nervous system', '555-0102', 'Building B, Floor 2'),
('Orthopedics', 'Bones and joints', '555-0103', 'Building A, Floor 4'),
('Pediatrics', 'Children healthcare', '555-0104', 'Building C, Floor 1');

-- Insert sample users
INSERT INTO users (username, email, password, role, full_name) VALUES
('admin', 'admin@hospital.com', 'pbkdf2:sha256:600000$xxxx$xxxx', 'admin', 'Admin User'),
('doctor1', 'dr.smith@hospital.com', 'pbkdf2:sha256:600000$xxxx$xxxx', 'doctor', 'Dr. John Smith'),
('doctor2', 'dr.jones@hospital.com', 'pbkdf2:sha256:600000$xxxx$xxxx', 'doctor', 'Dr. Sarah Jones'),
('patient1', 'patient1@email.com', 'pbkdf2:sha256:600000$xxxx$xxxx', 'patient', 'John Doe'),
('patient2', 'patient2@email.com', 'pbkdf2:sha256:600000$xxxx$xxxx', 'patient', 'Jane Smith');

-- Insert sample doctors
INSERT INTO doctors (user_id, first_name, last_name, specialization, license_number, phone, experience_years, consultation_fee, department_id) VALUES
(2, 'John', 'Smith', 'Cardiologist', 'LIC001', '555-1001', 15, 150.00, 1),
(3, 'Sarah', 'Jones', 'Neurologist', 'LIC002', '555-1002', 12, 150.00, 2);

-- Insert sample patients
INSERT INTO patients (user_id, first_name, last_name, date_of_birth, gender, blood_group, phone, address, city, state, zip_code, insurance_id, allergies) VALUES
(4, 'John', 'Doe', '1980-05-15', 'Male', 'O+', '555-2001', '123 Main St', 'Springfield', 'IL', '62701', 'INS001', 'Penicillin'),
(5, 'Jane', 'Smith', '1990-08-20', 'Female', 'A+', '555-2002', '456 Oak Ave', 'Springfield', 'IL', '62702', 'INS002', 'None');

-- Insert sample medicines
INSERT INTO medicines (name, generic_name, manufacturer, category, strength, unit, price, quantity_in_stock, expiry_date) VALUES
('Aspirin', 'Acetylsalicylic acid', 'Bayer', 'Analgesic', '500mg', 'tablet', 2.50, 500, '2025-12-31'),
('Amoxicillin', 'Amoxicillin trihydrate', 'GlaxoSmithKline', 'Antibiotic', '500mg', 'capsule', 5.00, 300, '2025-10-31'),
('Metformin', 'Metformin hydrochloride', 'Merck', 'Antidiabetic', '500mg', 'tablet', 3.00, 400, '2026-06-30'),
('Lisinopril', 'Lisinopril', 'AstraZeneca', 'Antihypertensive', '10mg', 'tablet', 4.50, 250, '2025-11-30');

-- Insert sample appointments
INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason, status) VALUES
(1, 1, DATE_ADD(CURDATE(), INTERVAL 7 DAY), '10:00', 'Heart checkup', 'scheduled'),
(2, 2, DATE_ADD(CURDATE(), INTERVAL 5 DAY), '14:00', 'Migraine consultation', 'scheduled');

-- Insert sample medical records
INSERT INTO medical_records (patient_id, doctor_id, diagnosis, symptoms, treatment) VALUES
(1, 1, 'Hypertension', 'High blood pressure readings', 'Prescribed Lisinopril 10mg daily'),
(2, 2, 'Migraine', 'Recurring headaches', 'Prescribed Aspirin and rest');

-- Insert sample prescriptions
INSERT INTO prescriptions (patient_id, doctor_id, medicine_id, dosage, frequency, duration_days) VALUES
(1, 1, 4, '10mg', 'Once daily', 30),
(2, 2, 1, '500mg', 'Twice daily', 7);

-- Insert sample bills
INSERT INTO bills (patient_id, total_amount, paid_amount, pending_amount, status, description) VALUES
(1, 500.00, 300.00, 200.00, 'partial', 'Consultation and tests'),
(2, 350.00, 0.00, 350.00, 'pending', 'Consultation fee');

-- Insert sample lab tests
INSERT INTO lab_tests (patient_id, doctor_id, test_name, normal_range, result_value, status) VALUES
(1, 1, 'Blood Pressure', '120/80', '145/95', 'completed'),
(2, 2, 'CT Scan', 'Normal', 'Pending analysis', 'pending');
