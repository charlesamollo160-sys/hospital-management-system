from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required
from backend.models import db, User
from backend.utils import hash_password, check_password, success_response, error_response

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        # Validation
        if not data or not data.get('username') or not data.get('email') or not data.get('password'):
            return error_response('Missing required fields', 400)
        
        # Check if user exists
        if User.query.filter_by(username=data['username']).first():
            return error_response('Username already exists', 409)
        
        if User.query.filter_by(email=data['email']).first():
            return error_response('Email already exists', 409)
        
        # Create new user
        user = User(
            username=data['username'],
            email=data['email'],
            password=hash_password(data['password']),
            full_name=data.get('full_name', ''),
            role=data.get('role', 'user')
        )
        
        db.session.add(user)
        db.session.commit()
        
        return success_response(
            {'id': user.id, 'username': user.username, 'email': user.email},
            'User registered successfully',
            201
        )
    
    except Exception as e:
        db.session.rollback()
        return error_response(f'Error: {str(e)}', 500)

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data or not data.get('username') or not data.get('password'):
            return error_response('Missing username or password', 400)
        
        user = User.query.filter_by(username=data['username']).first()
        
        if not user or not check_password(data['password'], user.password):
            return error_response('Invalid credentials', 401)
        
        if not user.is_active:
            return error_response('User account is inactive', 403)
        
        # Create JWT token
        access_token = create_access_token(identity=user.id)
        
        return success_response({
            'access_token': access_token,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'role': user.role,
                'full_name': user.full_name
            }
        }, 'Login successful')
    
    except Exception as e:
        return error_response(f'Error: {str(e)}', 500)

@auth_bp.route('/verify', methods=['POST'])
@jwt_required()
def verify():
    """Verify JWT token"""
    return success_response({'message': 'Token is valid'})
