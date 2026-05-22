"""
Flask application factory and middleware setup
"""
import os
from flask import Flask
from datetime import datetime

def create_error_handler(app):
    """Register error handlers"""
    
    @app.errorhandler(400)
    def bad_request(error):
        from flask import jsonify
        return jsonify({'error': 'Bad request'}), 400
    
    @app.errorhandler(404)
    def not_found(error):
        from flask import jsonify
        return jsonify({'error': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def server_error(error):
        from flask import jsonify
        return jsonify({'error': 'Internal server error'}), 500

def create_request_handlers(app):
    """Register request handlers"""
    
    @app.before_request
    def before_request():
        pass
    
    @app.after_request
    def after_request(response):
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        return response

class AppConfig:
    """Application configuration helper"""
    
    @staticmethod
    def get_config_dict():
        """Get configuration dictionary"""
        return {
            'app_name': 'Hospital Management System',
            'version': '1.0.0',
            'author': 'HMS Team',
            'environment': os.getenv('FLASK_ENV', 'development'),
            'debug': os.getenv('DEBUG', 'True').lower() == 'true'
        }
