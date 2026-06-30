from functools import wraps 
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request 


def require_auth(fn):
    @wraps(fn)
    def wrapper(*args, **kwangs):
        try:
            verify_jwt_in_request()
        except Exception:
            return jsonify({
                'error': 'Unathorized'
            }), 401
        return fn(*args, **kwangs)
    return wrapper 

