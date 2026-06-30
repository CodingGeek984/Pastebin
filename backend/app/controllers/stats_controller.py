from flask import jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from config.database import db

from models.paste import Paste 
from models.user import User 

class StatsController:

    @staticmethod
    @jwt_required()
    def dashboard():
        user_id = int(get_jwt_identity())
        return jsonify({
            "pastes": Paste.query.filter_by(user_id=user_id).count(),
            "public_pastes": Paste.query.filter_by(user_id=user_id, visibility="public").count(),
            "private_pastes": Paste.query.filter_by(user_id=user_id, visibility="private").count(),
            "views": sum(paste.views for paste in Paste.query.filter_by(user_id=user_id).all())
        }), 200



    @staticmethod
    @jwt_required()
    def top_pastes():
        
        pastes = Paste.query.order_by(
            Paste.views.desc()
        ).limit(5).all()

        result = []

        for paste in pastes:
            result.append({
                'id': paste.id,
                'title': paste.title,
                'views': paste.views 
            })

        return jsonify(result), 200



    @staticmethod
    @jwt_required()
    def top_users():
        
        users = User.query.order_by(
            User.created_at.desc()
        ).limit(10).all()

        result = []

        for user in users:
            result.append({
                "id": user.id,
                "username": user.username,
                "pastes_count": len(user.pastes)
            })

        return jsonify(result), 200



    @staticmethod
    @jwt_required()
    def recent_pastes():
        pastes = Paste.query.order_by(Paste.created_at.desc()).limit(10).all()
        return jsonify([paste.to_dict() for paste in pastes]), 200
