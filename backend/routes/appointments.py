from flask import Blueprint, request
from backend.models import db, Appointment, Patient, Doctor
from backend.utils import success_response, error_response, token_required
from datetime import datetime

appointment_bp = Blueprint('appointments', __name__, url_prefix='/api/appointments')

@appointment_bp.route('', methods=['GET'])
@token_required
def get_appointments(current_user_id):
    """Get all appointments"""
    try:
        appointments = Appointment.query.all()
        appointment_data = []
        for apt in appointments:
            appointment_data.append({
                'id': apt.id,
                'patient': f"{apt.patient.first_name} {apt.patient.last_name}",
                'doctor': f"{apt.doctor.first_name} {apt.doctor.last_name}",
                'date': str(apt.appointment_date),
                'time': apt.appointment_time,
                'reason': apt.reason,
                'status': apt.status
            })
        return success_response(appointment_data, 'Appointments retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@appointment_bp.route('/<int:appointment_id>', methods=['GET'])
@token_required
def get_appointment(current_user_id, appointment_id):
    """Get appointment by ID"""
    try:
        apt = Appointment.query.get(appointment_id)
        if not apt:
            return error_response('Appointment not found', 404)
        
        appointment_data = {
            'id': apt.id,
            'patient_id': apt.patient_id,
            'patient': f"{apt.patient.first_name} {apt.patient.last_name}",
            'doctor_id': apt.doctor_id,
            'doctor': f"{apt.doctor.first_name} {apt.doctor.last_name}",
            'date': str(apt.appointment_date),
            'time': apt.appointment_time,
            'reason': apt.reason,
            'status': apt.status,
            'notes': apt.notes
        }
        return success_response(appointment_data, 'Appointment retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@appointment_bp.route('', methods=['POST'])
@token_required
def create_appointment(current_user_id):
    """Create new appointment"""
    try:
        data = request.get_json()
        
        # Validate patient and doctor exist
        patient = Patient.query.get(data.get('patient_id'))
        if not patient:
            return error_response('Patient not found', 404)
        
        doctor = Doctor.query.get(data.get('doctor_id'))
        if not doctor:
            return error_response('Doctor not found', 404)
        
        # Create appointment
        appointment = Appointment(
            patient_id=data.get('patient_id'),
            doctor_id=data.get('doctor_id'),
            appointment_date=datetime.strptime(data.get('appointment_date'), '%Y-%m-%d'),
            appointment_time=data.get('appointment_time'),
            reason=data.get('reason'),
            status=data.get('status', 'scheduled'),
            notes=data.get('notes')
        )
        
        db.session.add(appointment)
        db.session.commit()
        
        return success_response(
            {'id': appointment.id},
            'Appointment created successfully',
            201
        )
    except ValueError as e:
        return error_response(f'Invalid date format: {str(e)}', 400)
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@appointment_bp.route('/<int:appointment_id>', methods=['PUT'])
@token_required
def update_appointment(current_user_id, appointment_id):
    """Update appointment"""
    try:
        apt = Appointment.query.get(appointment_id)
        if not apt:
            return error_response('Appointment not found', 404)
        
        data = request.get_json()
        
        if 'status' in data:
            apt.status = data['status']
        if 'notes' in data:
            apt.notes = data['notes']
        if 'reason' in data:
            apt.reason = data['reason']
        if 'appointment_time' in data:
            apt.appointment_time = data['appointment_time']
        
        apt.updated_at = datetime.utcnow()
        db.session.commit()
        
        return success_response({'id': apt.id}, 'Appointment updated successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@appointment_bp.route('/<int:appointment_id>', methods=['DELETE'])
@token_required
def delete_appointment(current_user_id, appointment_id):
    """Cancel/Delete appointment"""
    try:
        apt = Appointment.query.get(appointment_id)
        if not apt:
            return error_response('Appointment not found', 404)
        
        apt.status = 'cancelled'
        db.session.commit()
        
        return success_response({}, 'Appointment cancelled successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)
