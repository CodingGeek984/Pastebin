from flask import jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from config.database import db

from models.user import User 
from models.paste import Paste 


class UserController:

    @staticmethod
    @jwt_required()
    def show(id):

        user = User.query.get(id)

        if not user:
            return jsonify({
                'success': False,
                'message': 'User not found'
            }), 404
        else:
            db.session.commit()
            return jsonify({
                'user': user.to_dict(),
                'success': True 
            }), 200

    
    @staticmethod 
    @jwt_required()
    def update(id):
        
        user = User.query.get(id)

        if not user:
            return jsonify({
                'sucess': False,
                'message': 'User not found'
            }), 404

        data = request.get_json()
        user.username = data.get("username", user.username)
        user.email = data.get("email", user.email)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'User updated'
        }), 200



    @staticmethod 
    @jwt_required()
    def delete(id):
        
        user = User.query.get(id)

        if not user:
            return jsonify({
                'success': False,
                'message': 'User not found'
            }), 404
        else:
            db.session.delete(user)
            db.session.commit()

            return jsonify({
                'success': True,
                'message': 'User deleted'
            }), 200

        
    @staticmethod
    @jwt_required()
    def myPasted(paste_id):

        pastes = Paste.query.filter_by(user_id=paste_id).all()

        return jsonify([paste.to_dict() for paste in pastes]), 200


    
