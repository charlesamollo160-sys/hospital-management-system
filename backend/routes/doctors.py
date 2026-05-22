from flask import Blueprint, request
from backend.models import db, Doctor, User, Department
from backend.utils import success_response, error_response, token_required
from datetime import datetime

doctor_bp = Blueprint('doctors', __name__, url_prefix='/api/doctors')

@doctor_bp.route('', methods=['GET'])
@token_required
def get_doctors(current_user_id):
    """Get all doctors"""
    try:
        doctors = Doctor.query.all()
        doctor_data = []
        for doctor in doctors:
            doctor_data.append({
                'id': doctor.id,
                'first_name': doctor.first_name,
                'last_name': doctor.last_name,
                'specialization': doctor.specialization,
                'phone': doctor.phone,
                'email': doctor.user.email if doctor.user else None,
                'license_number': doctor.license_number,
                'experience_years': doctor.experience_years,
                'consultation_fee': float(doctor.consultation_fee),
                'is_available': doctor.is_available,
                'department': doctor.department.name if doctor.department else None
            })
        return success_response(doctor_data, 'Doctors retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@doctor_bp.route('/<int:doctor_id>', methods=['GET'])
@token_required
def get_doctor(current_user_id, doctor_id):
    """Get doctor by ID"""
    try:
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            return error_response('Doctor not found', 404)
        
        doctor_data = {
            'id': doctor.id,
            'first_name': doctor.first_name,
            'last_name': doctor.last_name,
            'specialization': doctor.specialization,
            'phone': doctor.phone,
            'email': doctor.user.email if doctor.user else None,
            'license_number': doctor.license_number,
            'experience_years': doctor.experience_years,
            'consultation_fee': float(doctor.consultation_fee),
            'is_available': doctor.is_available,
            'office_hours': doctor.office_hours,
            'department': doctor.department.name if doctor.department else None
        }
        return success_response(doctor_data, 'Doctor retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@doctor_bp.route('', methods=['POST'])
@token_required
def create_doctor(current_user_id):
    """Create new doctor"""
    try:
        data = request.get_json()
        
        # Check if user exists
        user_id = data.get('user_id')
        if user_id:
            user = User.query.get(user_id)
            if not user:
                return error_response('User not found', 404)
        
        # Create doctor
        doctor = Doctor(
            user_id=user_id or current_user_id,
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            specialization=data.get('specialization'),
            license_number=data.get('license_number'),
            phone=data.get('phone'),
            office_hours=data.get('office_hours'),
            experience_years=data.get('experience_years'),
            consultation_fee=data.get('consultation_fee', 0.00),
            is_available=data.get('is_available', True),
            department_id=data.get('department_id')
        )
        
        db.session.add(doctor)
        db.session.commit()
        
        return success_response(
            {'id': doctor.id, 'first_name': doctor.first_name, 'last_name': doctor.last_name},
            'Doctor created successfully',
            201
        )
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@doctor_bp.route('/<int:doctor_id>', methods=['PUT'])
@token_required
def update_doctor(current_user_id, doctor_id):
    """Update doctor"""
    try:
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            return error_response('Doctor not found', 404)
        
        data = request.get_json()
        
        if 'first_name' in data:
            doctor.first_name = data['first_name']
        if 'last_name' in data:
            doctor.last_name = data['last_name']
        if 'phone' in data:
            doctor.phone = data['phone']
        if 'consultation_fee' in data:
            doctor.consultation_fee = data['consultation_fee']
        if 'is_available' in data:
            doctor.is_available = data['is_available']
        if 'office_hours' in data:
            doctor.office_hours = data['office_hours']
        
        doctor.updated_at = datetime.utcnow()
        db.session.commit()
        
        return success_response({'id': doctor.id}, 'Doctor updated successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@doctor_bp.route('/<int:doctor_id>', methods=['DELETE'])
@token_required
def delete_doctor(current_user_id, doctor_id):
    """Delete doctor"""
    try:
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            return error_response('Doctor not found', 404)
        
        db.session.delete(doctor)
        db.session.commit()
        
        return success_response({}, 'Doctor deleted successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)
