// API Base URL
const API_BASE_URL = 'http://localhost:5000/api';

// Token storage
let authToken = localStorage.getItem('authToken');

// API Error Handler
function handleApiError(error) {
    console.error('API Error:', error);
    alert('An error occurred. Please try again.');
}

// Make API Request
async function apiRequest(endpoint, method = 'GET', data = null) {
    const headers = {
        'Content-Type': 'application/json'
    };

    if (authToken) {
        headers['Authorization'] = `Bearer ${authToken}`;
    }

    const config = {
        method,
        headers
    };

    if (data && (method === 'POST' || method === 'PUT')) {
        config.body = JSON.stringify(data);
    }

    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, config);
        
        if (response.status === 401) {
            logout();
            return null;
        }

        const result = await response.json();
        return result;
    } catch (error) {
        handleApiError(error);
        return null;
    }
}

// Authentication API
const AuthAPI = {
    register: (username, email, password, fullName) =>
        apiRequest('/auth/register', 'POST', { username, email, password, full_name: fullName }),
    
    login: (username, password) =>
        apiRequest('/auth/login', 'POST', { username, password }),
    
    verify: () =>
        apiRequest('/auth/verify', 'POST')
};

// Patients API
const PatientsAPI = {
    getAll: () =>
        apiRequest('/patients'),
    
    getById: (id) =>
        apiRequest(`/patients/${id}`),
    
    create: (data) =>
        apiRequest('/patients', 'POST', data),
    
    update: (id, data) =>
        apiRequest(`/patients/${id}`, 'PUT', data),
    
    delete: (id) =>
        apiRequest(`/patients/${id}`, 'DELETE')
};

// Doctors API
const DoctorsAPI = {
    getAll: () =>
        apiRequest('/doctors'),
    
    getById: (id) =>
        apiRequest(`/doctors/${id}`),
    
    create: (data) =>
        apiRequest('/doctors', 'POST', data),
    
    update: (id, data) =>
        apiRequest(`/doctors/${id}`, 'PUT', data),
    
    delete: (id) =>
        apiRequest(`/doctors/${id}`, 'DELETE')
};

// Appointments API
const AppointmentsAPI = {
    getAll: () =>
        apiRequest('/appointments'),
    
    getById: (id) =>
        apiRequest(`/appointments/${id}`),
    
    create: (data) =>
        apiRequest('/appointments', 'POST', data),
    
    update: (id, data) =>
        apiRequest(`/appointments/${id}`, 'PUT', data),
    
    delete: (id) =>
        apiRequest(`/appointments/${id}`, 'DELETE')
};

// Billing API
const BillingAPI = {
    getAll: () =>
        apiRequest('/bills'),
    
    getById: (id) =>
        apiRequest(`/bills/${id}`),
    
    create: (data) =>
        apiRequest('/bills', 'POST', data),
    
    pay: (id, amount) =>
        apiRequest(`/bills/${id}/pay`, 'POST', { amount }),
    
    delete: (id) =>
        apiRequest(`/bills/${id}`, 'DELETE')
};
