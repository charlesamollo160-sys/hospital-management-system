from functools import wraps
from flask import request, jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash

def token_required(f):
    """Decorator to require JWT token"""
    @wraps(f)
    def decorated(*args, **kwargs):
        try:
            verify_jwt_in_request()
            current_user_id = get_jwt_identity()
            return f(current_user_id, *args, **kwargs)
        except Exception as e:
            return jsonify({'error': 'Unauthorized'}), 401
    return decorated

def role_required(roles):
    """Decorator to require specific role"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            from backend.models import User, db
            try:
                verify_jwt_in_request()
                user_id = get_jwt_identity()
                user = db.session.get(User, user_id)
                
                if not user or user.role not in roles:
                    return jsonify({'error': 'Insufficient permissions'}), 403
                    
                return f(*args, **kwargs)
            except Exception as e:
                return jsonify({'error': 'Unauthorized'}), 401
        return decorated_function
    return decorator

def hash_password(password):
    """Hash a password"""
    return generate_password_hash(password)

def check_password(password, hashed):
    """Check a password against its hash"""
    return check_password_hash(hashed, password)

def success_response(data, message='Success', status_code=200):
    """Format success response"""
    return jsonify({
        'success': True,
        'message': message,
        'data': data
    }), status_code

def error_response(message, status_code=400, errors=None):
    """Format error response"""
    response = {
        'success': False,
        'message': message
    }
    if errors:
        response['errors'] = errors
    return jsonify(response), status_code
