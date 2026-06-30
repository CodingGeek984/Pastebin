from flask import jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from config.database import db

from models.like import Like 
from models.paste import Paste

class LikeController:

    @staticmethod
    @jwt_required()
    def like(paste_id):
        user_id = int(get_jwt_identity())

        paste = Paste.query.get(paste_id)
        if not paste:
            return jsonify({"success": False, "message": "Paste not found"}), 404

        like = Like.query.filter_by(user_id=user_id, paste_id=paste_id).first()
        if like:
            return jsonify({"success": True, "message": "Already liked"}), 200

        like = Like(user_id=user_id, paste_id=paste_id)
        db.session.add(like)
        db.session.commit()

        return jsonify({
            'success': True, 
            'message': 'Liked'
        }), 200


    @staticmethod
    @jwt_required()
    def unlike(paste_id):

        user_id = int(get_jwt_identity())
        like = Like.query.filter_by(user_id=user_id, paste_id=paste_id).first()

        if not like:
            return jsonify({
                'message': 'Like not found'
            }), 404 

        db.session.delete(like)
        db.session.commit()

        return jsonify({
            'message': 'Unliked'
        }), 200


    @staticmethod
    def getLikes(paste_id):

        count = Like.query.filter_by(paste_id=paste_id).count()
        return jsonify({"paste_id": paste_id, "likes": count}), 200
