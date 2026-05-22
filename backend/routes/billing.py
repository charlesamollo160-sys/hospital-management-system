from flask import Blueprint, request
from backend.models import db, Bill, Patient
from backend.utils import success_response, error_response, token_required
from datetime import datetime
from decimal import Decimal

billing_bp = Blueprint('billing', __name__, url_prefix='/api/bills')

@billing_bp.route('', methods=['GET'])
@token_required
def get_bills(current_user_id):
    """Get all bills"""
    try:
        bills = Bill.query.all()
        bill_data = []
        for bill in bills:
            bill_data.append({
                'id': bill.id,
                'patient': f"{bill.patient.first_name} {bill.patient.last_name}",
                'total_amount': float(bill.total_amount),
                'paid_amount': float(bill.paid_amount),
                'pending_amount': float(bill.pending_amount),
                'status': bill.status,
                'bill_date': str(bill.bill_date)
            })
        return success_response(bill_data, 'Bills retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@billing_bp.route('/<int:bill_id>', methods=['GET'])
@token_required
def get_bill(current_user_id, bill_id):
    """Get bill by ID"""
    try:
        bill = Bill.query.get(bill_id)
        if not bill:
            return error_response('Bill not found', 404)
        
        bill_data = {
            'id': bill.id,
            'patient_id': bill.patient_id,
            'patient': f"{bill.patient.first_name} {bill.patient.last_name}",
            'total_amount': float(bill.total_amount),
            'paid_amount': float(bill.paid_amount),
            'pending_amount': float(bill.pending_amount),
            'status': bill.status,
            'description': bill.description,
            'bill_date': str(bill.bill_date),
            'service_date': str(bill.service_date) if bill.service_date else None
        }
        return success_response(bill_data, 'Bill retrieved successfully')
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@billing_bp.route('', methods=['POST'])
@token_required
def create_bill(current_user_id):
    """Create new bill"""
    try:
        data = request.get_json()
        
        # Validate patient exists
        patient = Patient.query.get(data.get('patient_id'))
        if not patient:
            return error_response('Patient not found', 404)
        
        total_amount = Decimal(str(data.get('total_amount', 0)))
        paid_amount = Decimal(str(data.get('paid_amount', 0)))
        pending_amount = total_amount - paid_amount
        
        bill = Bill(
            patient_id=data.get('patient_id'),
            service_date=datetime.strptime(data.get('service_date'), '%Y-%m-%d').date() if data.get('service_date') else datetime.utcnow().date(),
            total_amount=total_amount,
            paid_amount=paid_amount,
            pending_amount=pending_amount,
            status=data.get('status', 'pending'),
            description=data.get('description')
        )
        
        db.session.add(bill)
        db.session.commit()
        
        return success_response(
            {'id': bill.id},
            'Bill created successfully',
            201
        )
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@billing_bp.route('/<int:bill_id>/pay', methods=['POST'])
@token_required
def pay_bill(current_user_id, bill_id):
    """Record payment for a bill"""
    try:
        bill = Bill.query.get(bill_id)
        if not bill:
            return error_response('Bill not found', 404)
        
        data = request.get_json()
        payment_amount = Decimal(str(data.get('amount', 0)))
        
        bill.paid_amount += payment_amount
        bill.pending_amount = bill.total_amount - bill.paid_amount
        
        if bill.pending_amount <= 0:
            bill.status = 'paid'
        else:
            bill.status = 'partial'
        
        bill.updated_at = datetime.utcnow()
        db.session.commit()
        
        return success_response(
            {
                'id': bill.id,
                'paid_amount': float(bill.paid_amount),
                'pending_amount': float(bill.pending_amount),
                'status': bill.status
            },
            'Payment recorded successfully'
        )
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@billing_bp.route('/<int:bill_id>', methods=['DELETE'])
@token_required
def delete_bill(current_user_id, bill_id):
    """Delete bill"""
    try:
        bill = Bill.query.get(bill_id)
        if not bill:
            return error_response('Bill not found', 404)
        
        db.session.delete(bill)
        db.session.commit()
        
        return success_response({}, 'Bill deleted successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)
