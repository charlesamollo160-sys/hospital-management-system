// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    if (authToken) {
        loadDashboardData();
    } else {
        navigateTo('login');
    }

    // Form submissions
    document.getElementById('patient-form')?.addEventListener('submit', handlePatientSubmit);
    document.getElementById('doctor-form')?.addEventListener('submit', handleDoctorSubmit);
    document.getElementById('appointment-form')?.addEventListener('submit', handleAppointmentSubmit);
    document.getElementById('bill-form')?.addEventListener('submit', handleBillSubmit);
});

// Page Navigation
function navigateTo(page) {
    // Hide all pages
    document.querySelectorAll('.page-content').forEach(el => {
        el.classList.remove('active');
    });

    // Show selected page
    const pageEl = document.getElementById(page);
    if (pageEl) {
        pageEl.classList.add('active');

        // Load data when page is activated
        switch(page) {
            case 'patients':
                loadPatients();
                break;
            case 'doctors':
                loadDoctors();
                break;
            case 'appointments':
                loadAppointments();
                break;
            case 'billing':
                loadBilling();
                break;
            case 'pharmacy':
                loadPharmacy();
                break;
            case 'staff':
                loadStaff();
                break;
            case 'dashboard':
                loadDashboardData();
                break;
        }
    }
}

// Load Dashboard Data
async function loadDashboardData() {
    const patients = await PatientsAPI.getAll();
    const doctors = await DoctorsAPI.getAll();

    if (patients?.data) {
        document.getElementById('total-patients').textContent = patients.data.length;
    }

    if (doctors?.data) {
        document.getElementById('total-doctors').textContent = doctors.data.length;
    }

    // Load appointments and bills for counts
    const appointments = await AppointmentsAPI.getAll();
    if (appointments?.data) {
        document.getElementById('appointments-today').textContent = appointments.data.length;
    }

    const bills = await BillingAPI.getAll();
    if (bills?.data) {
        const pending = bills.data.filter(b => b.status === 'pending').length;
        document.getElementById('pending-bills').textContent = pending;
    }
}

// Load Patients
async function loadPatients() {
    const result = await PatientsAPI.getAll();
    const tbody = document.getElementById('patients-table-body');

    if (!result?.data || result.data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" class="text-center">No patients found</td></tr>';
        return;
    }

    tbody.innerHTML = result.data.map(patient => `
        <tr>
            <td>${patient.id}</td>
            <td>${patient.first_name} ${patient.last_name}</td>
            <td>${patient.phone || '-'}</td>
            <td>${patient.blood_group || '-'}</td>
            <td>${patient.insurance_id || '-'}</td>
            <td>
                <button class="btn btn-primary" onclick="editPatient(${patient.id})">Edit</button>
                <button class="btn btn-danger" onclick="deletePatient(${patient.id})">Delete</button>
            </td>
        </tr>
    `).join('');
}

// Load Doctors
async function loadDoctors() {
    const result = await DoctorsAPI.getAll();
    const tbody = document.getElementById('doctors-table-body');

    if (!result?.data || result.data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="text-center">No doctors found</td></tr>';
        return;
    }

    tbody.innerHTML = result.data.map(doctor => `
        <tr>
            <td>${doctor.id}</td>
            <td>${doctor.first_name} ${doctor.last_name}</td>
            <td>${doctor.specialization}</td>
            <td>${doctor.phone || '-'}</td>
            <td>$${doctor.consultation_fee}</td>
            <td>${doctor.is_available ? '✓' : '✗'}</td>
            <td>
                <button class="btn btn-primary" onclick="editDoctor(${doctor.id})">Edit</button>
                <button class="btn btn-danger" onclick="deleteDoctor(${doctor.id})">Delete</button>
            </td>
        </tr>
    `).join('');
}

// Load Appointments
async function loadAppointments() {
    const result = await AppointmentsAPI.getAll();
    const tbody = document.getElementById('appointments-table-body');

    if (!result?.data || result.data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="text-center">No appointments found</td></tr>';
        return;
    }

    tbody.innerHTML = result.data.map(apt => `
        <tr>
            <td>${apt.id}</td>
            <td>${apt.patient}</td>
            <td>${apt.doctor}</td>
            <td>${apt.date}</td>
            <td>${apt.time}</td>
            <td><span class="badge badge-${apt.status}">${apt.status}</span></td>
            <td>
                <button class="btn btn-primary" onclick="editAppointment(${apt.id})">Edit</button>
                <button class="btn btn-danger" onclick="deleteAppointment(${apt.id})">Cancel</button>
            </td>
        </tr>
    `).join('');

    // Load patient and doctor dropdowns
    const patients = await PatientsAPI.getAll();
    const doctors = await DoctorsAPI.getAll();

    if (patients?.data) {
        const select = document.getElementById('appointment-patient');
        select.innerHTML = '<option value="">Select Patient</option>' +
            patients.data.map(p => `<option value="${p.id}">${p.first_name} ${p.last_name}</option>`).join('');
    }

    if (doctors?.data) {
        const select = document.getElementById('appointment-doctor');
        select.innerHTML = '<option value="">Select Doctor</option>' +
            doctors.data.map(d => `<option value="${d.id}">${d.first_name} ${d.last_name}</option>`).join('');
    }
}

// Load Billing
async function loadBilling() {
    const result = await BillingAPI.getAll();
    const tbody = document.getElementById('billing-table-body');

    if (!result?.data || result.data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="text-center">No bills found</td></tr>';
        return;
    }

    tbody.innerHTML = result.data.map(bill => `
        <tr>
            <td>${bill.id}</td>
            <td>${bill.patient}</td>
            <td>$${bill.total_amount}</td>
            <td>$${bill.paid_amount}</td>
            <td>$${bill.pending_amount}</td>
            <td><span class="badge badge-${bill.status}">${bill.status}</span></td>
            <td>
                <button class="btn btn-primary" onclick="viewBill(${bill.id})">View</button>
                <button class="btn btn-danger" onclick="deleteBill(${bill.id})">Delete</button>
            </td>
        </tr>
    `).join('');

    // Load patient dropdown
    const patients = await PatientsAPI.getAll();
    if (patients?.data) {
        const select = document.getElementById('bill-patient');
        select.innerHTML = '<option value="">Select Patient</option>' +
            patients.data.map(p => `<option value="${p.id}">${p.first_name} ${p.last_name}</option>`).join('');
    }
}

// Load Pharmacy
async function loadPharmacy() {
    // This would load medicines and prescriptions
    const tbody = document.getElementById('medicines-table-body');
    tbody.innerHTML = '<tr><td colspan="6" class="text-center">Pharmacy module - To be implemented</td></tr>';
}

// Load Staff
async function loadStaff() {
    const tbody = document.getElementById('staff-table-body');
    tbody.innerHTML = '<tr><td colspan="6" class="text-center">Staff module - To be implemented</td></tr>';
}

// Form Handlers
async function handlePatientSubmit(e) {
    e.preventDefault();

    const data = {
        first_name: document.getElementById('patient-first-name').value,
        last_name: document.getElementById('patient-last-name').value,
        date_of_birth: document.getElementById('patient-dob').value,
        gender: document.getElementById('patient-gender').value,
        phone: document.getElementById('patient-phone').value,
        blood_group: document.getElementById('patient-blood-group').value,
        address: document.getElementById('patient-address').value
    };

    const result = await PatientsAPI.create(data);
    if (result?.success) {
        alert('Patient registered successfully!');
        closeModal('patient-modal');
        loadPatients();
        document.getElementById('patient-form').reset();
    }
}

async function handleDoctorSubmit(e) {
    e.preventDefault();

    const data = {
        first_name: document.getElementById('doctor-first-name').value,
        last_name: document.getElementById('doctor-last-name').value,
        specialization: document.getElementById('doctor-specialization').value,
        license_number: document.getElementById('doctor-license').value,
        phone: document.getElementById('doctor-phone').value,
        consultation_fee: parseFloat(document.getElementById('doctor-fee').value) || 0
    };

    const result = await DoctorsAPI.create(data);
    if (result?.success) {
        alert('Doctor added successfully!');
        closeModal('doctor-modal');
        loadDoctors();
        document.getElementById('doctor-form').reset();
    }
}

async function handleAppointmentSubmit(e) {
    e.preventDefault();

    const data = {
        patient_id: parseInt(document.getElementById('appointment-patient').value),
        doctor_id: parseInt(document.getElementById('appointment-doctor').value),
        appointment_date: document.getElementById('appointment-date').value,
        appointment_time: document.getElementById('appointment-time').value,
        reason: document.getElementById('appointment-reason').value
    };

    const result = await AppointmentsAPI.create(data);
    if (result?.success) {
        alert('Appointment scheduled successfully!');
        closeModal('appointment-modal');
        loadAppointments();
        document.getElementById('appointment-form').reset();
    }
}

async function handleBillSubmit(e) {
    e.preventDefault();

    const data = {
        patient_id: parseInt(document.getElementById('bill-patient').value),
        total_amount: parseFloat(document.getElementById('bill-amount').value),
        description: document.getElementById('bill-description').value
    };

    const result = await BillingAPI.create(data);
    if (result?.success) {
        alert('Bill created successfully!');
        closeModal('bill-modal');
        loadBilling();
        document.getElementById('bill-form').reset();
    }
}

// Delete Functions
async function deletePatient(id) {
    if (confirm('Are you sure you want to delete this patient?')) {
        const result = await PatientsAPI.delete(id);
        if (result?.success) {
            loadPatients();
        }
    }
}

async function deleteDoctor(id) {
    if (confirm('Are you sure you want to delete this doctor?')) {
        const result = await DoctorsAPI.delete(id);
        if (result?.success) {
            loadDoctors();
        }
    }
}

async function deleteAppointment(id) {
    if (confirm('Are you sure you want to cancel this appointment?')) {
        const result = await AppointmentsAPI.delete(id);
        if (result?.success) {
            loadAppointments();
        }
    }
}

async function deleteBill(id) {
    if (confirm('Are you sure you want to delete this bill?')) {
        const result = await BillingAPI.delete(id);
        if (result?.success) {
            loadBilling();
        }
    }
}

// Modal Functions
function showModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.add('show');
    }
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.remove('show');
    }
}

// Logout
function logout() {
    localStorage.removeItem('authToken');
    window.location.href = 'login.html';
}

// Close modal when clicking outside
window.addEventListener('click', function(event) {
    if (event.target.classList.contains('modal')) {
        event.target.classList.remove('show');
    }
});
