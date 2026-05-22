from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from backend.models import db, Patient, User
from backend.utils import success_response, error_response, token_required
from datetime import datetime

patient_bp = Blueprint('patients', __name__, url_prefix='/api/patients')

@patient_bp.route('', methods=['GET'])
@token_required
def get_patients(current_user_id):
    """Get all patients"""
    try:
        patients = Patient.query.all()
        patient_data = []
        for patient in patients:
            patient_data.append({
                'id': patient.id,
                'first_name': patient.first_name,
                'last_name': patient.last_name,
                'date_of_birth': str(patient.date_of_birth),
                'gender': patient.gender,
                'phone': patient.phone,
                'email': patient.user.email if patient.user else None,
                'blood_group': patient.blood_group,
                'address': patient.address,
                'insurance_id': patient.insurance_id
            })
        return success_response(patient_data, 'Patients retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@patient_bp.route('/<int:patient_id>', methods=['GET'])
@token_required
def get_patient(current_user_id, patient_id):
    """Get patient by ID"""
    try:
        patient = Patient.query.get(patient_id)
        if not patient:
            return error_response('Patient not found', 404)
        
        patient_data = {
            'id': patient.id,
            'first_name': patient.first_name,
            'last_name': patient.last_name,
            'date_of_birth': str(patient.date_of_birth),
            'gender': patient.gender,
            'blood_group': patient.blood_group,
            'phone': patient.phone,
            'email': patient.user.email if patient.user else None,
            'address': patient.address,
            'city': patient.city,
            'state': patient.state,
            'zip_code': patient.zip_code,
            'emergency_contact': patient.emergency_contact,
            'emergency_phone': patient.emergency_phone,
            'allergies': patient.allergies,
            'medical_history': patient.medical_history,
            'insurance_provider': patient.insurance_provider,
            'insurance_id': patient.insurance_id
        }
        return success_response(patient_data, 'Patient retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@patient_bp.route('', methods=['POST'])
@token_required
def create_patient(current_user_id):
    """Create new patient"""
    try:
        data = request.get_json()
        
        # Check if user exists
        user_id = data.get('user_id')
        if user_id:
            user = User.query.get(user_id)
            if not user:
                return error_response('User not found', 404)
        
        # Create patient
        patient = Patient(
            user_id=user_id or current_user_id,
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            date_of_birth=datetime.strptime(data.get('date_of_birth'), '%Y-%m-%d').date(),
            gender=data.get('gender'),
            blood_group=data.get('blood_group'),
            phone=data.get('phone'),
            address=data.get('address'),
            city=data.get('city'),
            state=data.get('state'),
            zip_code=data.get('zip_code'),
            emergency_contact=data.get('emergency_contact'),
            emergency_phone=data.get('emergency_phone'),
            allergies=data.get('allergies'),
            medical_history=data.get('medical_history'),
            insurance_provider=data.get('insurance_provider'),
            insurance_id=data.get('insurance_id')
        )
        
        db.session.add(patient)
        db.session.commit()
        
        return success_response(
            {'id': patient.id, 'first_name': patient.first_name, 'last_name': patient.last_name},
            'Patient created successfully',
            201
        )
    except ValueError as e:
        return error_response(f'Invalid date format: {str(e)}', 400)
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@patient_bp.route('/<int:patient_id>', methods=['PUT'])
@token_required
def update_patient(current_user_id, patient_id):
    """Update patient"""
    try:
        patient = Patient.query.get(patient_id)
        if not patient:
            return error_response('Patient not found', 404)
        
        data = request.get_json()
        
        # Update fields if provided
        if 'first_name' in data:
            patient.first_name = data['first_name']
        if 'last_name' in data:
            patient.last_name = data['last_name']
        if 'phone' in data:
            patient.phone = data['phone']
        if 'address' in data:
            patient.address = data['address']
        if 'allergies' in data:
            patient.allergies = data['allergies']
        if 'medical_history' in data:
            patient.medical_history = data['medical_history']
        if 'blood_group' in data:
            patient.blood_group = data['blood_group']
        
        patient.updated_at = datetime.utcnow()
        db.session.commit()
        
        return success_response({'id': patient.id}, 'Patient updated successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@patient_bp.route('/<int:patient_id>', methods=['DELETE'])
@token_required
def delete_patient(current_user_id, patient_id):
    """Delete patient"""
    try:
        patient = Patient.query.get(patient_id)
        if not patient:
            return error_response('Patient not found', 404)
        
        db.session.delete(patient)
        db.session.commit()
        
        return success_response({}, 'Patient deleted successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)
