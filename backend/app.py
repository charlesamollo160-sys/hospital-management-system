import os
from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from backend.config import config
from backend.models import db

def create_app(config_name=None):
    """Create Flask application"""
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    JWTManager(app)
    
    # Register error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def server_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    # Register blueprints
    from backend.routes.auth import auth_bp
    from backend.routes.patients import patient_bp
    from backend.routes.doctors import doctor_bp
    from backend.routes.appointments import appointment_bp
    from backend.routes.billing import billing_bp
    from backend.routes.pharmacy import pharmacy_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(patient_bp)
    app.register_blueprint(doctor_bp)
    app.register_blueprint(appointment_bp)
    app.register_blueprint(billing_bp)
    app.register_blueprint(pharmacy_bp)
    
    # Health check endpoint
    @app.route('/api/health', methods=['GET'])
    def health():
        return jsonify({'status': 'OK', 'message': 'Hospital Management System API is running'}), 200
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    return app

if __name__ == '__main__':
    app = create_app()
    port = int(os.getenv('SERVER_PORT', 5000))
    host = os.getenv('SERVER_HOST', '0.0.0.0')
    app.run(host=host, port=port, debug=True)
