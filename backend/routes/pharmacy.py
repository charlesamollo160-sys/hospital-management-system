from flask import Blueprint, request
from backend.models import db, Medicine, Prescription, Patient, Doctor
from backend.utils import success_response, error_response, token_required
from datetime import datetime

pharmacy_bp = Blueprint('pharmacy', __name__, url_prefix='/api/pharmacy')

# Medicine Management
@pharmacy_bp.route('/medicines', methods=['GET'])
@token_required
def get_medicines(current_user_id):
    """Get all medicines"""
    try:
        medicines = Medicine.query.all()
        medicine_data = []
        for medicine in medicines:
            medicine_data.append({
                'id': medicine.id,
                'name': medicine.name,
                'generic_name': medicine.generic_name,
                'manufacturer': medicine.manufacturer,
                'category': medicine.category,
                'strength': medicine.strength,
                'price': float(medicine.price),
                'quantity_in_stock': medicine.quantity_in_stock,
                'expiry_date': str(medicine.expiry_date) if medicine.expiry_date else None
            })
        return success_response(medicine_data, 'Medicines retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@pharmacy_bp.route('/medicines', methods=['POST'])
@token_required
def create_medicine(current_user_id):
    """Add new medicine"""
    try:
        data = request.get_json()
        
        medicine = Medicine(
            name=data.get('name'),
            generic_name=data.get('generic_name'),
            manufacturer=data.get('manufacturer'),
            category=data.get('category'),
            strength=data.get('strength'),
            unit=data.get('unit'),
            price=data.get('price', 0.00),
            quantity_in_stock=data.get('quantity_in_stock', 0),
            expiry_date=datetime.strptime(data.get('expiry_date'), '%Y-%m-%d').date() if data.get('expiry_date') else None,
            side_effects=data.get('side_effects'),
            contraindications=data.get('contraindications')
        )
        
        db.session.add(medicine)
        db.session.commit()
        
        return success_response(
            {'id': medicine.id, 'name': medicine.name},
            'Medicine added successfully',
            201
        )
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@pharmacy_bp.route('/medicines/<int:medicine_id>', methods=['PUT'])
@token_required
def update_medicine(current_user_id, medicine_id):
    """Update medicine stock"""
    try:
        medicine = Medicine.query.get(medicine_id)
        if not medicine:
            return error_response('Medicine not found', 404)
        
        data = request.get_json()
        
        if 'quantity_in_stock' in data:
            medicine.quantity_in_stock = data['quantity_in_stock']
        if 'price' in data:
            medicine.price = data['price']
        
        db.session.commit()
        
        return success_response({'id': medicine.id}, 'Medicine updated successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@pharmacy_bp.route('/medicines/<int:medicine_id>', methods=['DELETE'])
@token_required
def delete_medicine(current_user_id, medicine_id):
    """Delete medicine"""
    try:
        medicine = Medicine.query.get(medicine_id)
        if not medicine:
            return error_response('Medicine not found', 404)
        
        db.session.delete(medicine)
        db.session.commit()
        
        return success_response({}, 'Medicine deleted successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

# Prescription Management
@pharmacy_bp.route('/prescriptions', methods=['GET'])
@token_required
def get_prescriptions(current_user_id):
    """Get all prescriptions"""
    try:
        prescriptions = Prescription.query.all()
        prescription_data = []
        for prescription in prescriptions:
            prescription_data.append({
                'id': prescription.id,
                'patient': f"{prescription.patient.first_name} {prescription.patient.last_name}",
                'doctor': f"{prescription.doctor.first_name} {prescription.doctor.last_name}",
                'medicine': prescription.medicine.name,
                'dosage': prescription.dosage,
                'frequency': prescription.frequency,
                'duration_days': prescription.duration_days,
                'status': prescription.status,
                'date': str(prescription.prescription_date)
            })
        return success_response(prescription_data, 'Prescriptions retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@pharmacy_bp.route('/prescriptions/<int:prescription_id>', methods=['GET'])
@token_required
def get_prescription(current_user_id, prescription_id):
    """Get prescription details"""
    try:
        prescription = Prescription.query.get(prescription_id)
        if not prescription:
            return error_response('Prescription not found', 404)
        
        prescription_data = {
            'id': prescription.id,
            'patient_id': prescription.patient_id,
            'patient': f"{prescription.patient.first_name} {prescription.patient.last_name}",
            'doctor_id': prescription.doctor_id,
            'doctor': f"{prescription.doctor.first_name} {prescription.doctor.last_name}",
            'medicine_id': prescription.medicine_id,
            'medicine': prescription.medicine.name,
            'dosage': prescription.dosage,
            'frequency': prescription.frequency,
            'duration_days': prescription.duration_days,
            'instructions': prescription.instructions,
            'status': prescription.status,
            'date': str(prescription.prescription_date)
        }
        return success_response(prescription_data, 'Prescription retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@pharmacy_bp.route('/prescriptions', methods=['POST'])
@token_required
def create_prescription(current_user_id):
    """Create new prescription"""
    try:
        data = request.get_json()
        
        # Validate data
        patient = Patient.query.get(data.get('patient_id'))
        if not patient:
            return error_response('Patient not found', 404)
        
        doctor = Doctor.query.get(data.get('doctor_id'))
        if not doctor:
            return error_response('Doctor not found', 404)
        
        medicine = Medicine.query.get(data.get('medicine_id'))
        if not medicine:
            return error_response('Medicine not found', 404)
        
        prescription = Prescription(
            patient_id=data.get('patient_id'),
            doctor_id=data.get('doctor_id'),
            medicine_id=data.get('medicine_id'),
            dosage=data.get('dosage'),
            frequency=data.get('frequency'),
            duration_days=data.get('duration_days'),
            instructions=data.get('instructions'),
            status=data.get('status', 'active')
        )
        
        db.session.add(prescription)
        db.session.commit()
        
        return success_response(
            {'id': prescription.id},
            'Prescription created successfully',
            201
        )
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@pharmacy_bp.route('/prescriptions/<int:prescription_id>', methods=['PUT'])
@token_required
def update_prescription(current_user_id, prescription_id):
    """Update prescription"""
    try:
        prescription = Prescription.query.get(prescription_id)
        if not prescription:
            return error_response('Prescription not found', 404)
        
        data = request.get_json()
        
        if 'status' in data:
            prescription.status = data['status']
        if 'dosage' in data:
            prescription.dosage = data['dosage']
        if 'frequency' in data:
            prescription.frequency = data['frequency']
        if 'instructions' in data:
            prescription.instructions = data['instructions']
        
        db.session.commit()
        
        return success_response({'id': prescription.id}, 'Prescription updated successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@pharmacy_bp.route('/prescriptions/<int:prescription_id>', methods=['DELETE'])
@token_required
def delete_prescription(current_user_id, prescription_id):
    """Delete prescription"""
    try:
        prescription = Prescription.query.get(prescription_id)
        if not prescription:
            return error_response('Prescription not found', 404)
        
        db.session.delete(prescription)
        db.session.commit()
        
        return success_response({}, 'Prescription deleted successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)
