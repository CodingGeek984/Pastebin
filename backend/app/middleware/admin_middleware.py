from functools import wraps
# pyrefly: ignore [missing-import]
from flask import jsonify
# pyrefly: ignore [missing-import]
from flask_jwt_extended import verify_jwt_in_request, get_jwt

def require_admin(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            verify_jwt_in_request()
            claims = get_jwt()
            if claims.get("role") != "admin":
                return jsonify({'error': 'Admin privileges required'}), 403
        except Exception:
            return jsonify({'error': 'Unauthorized'}), 401
        return fn(*args, **kwargs)
    return wrapper
