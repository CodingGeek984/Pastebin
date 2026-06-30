from flask import jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from config.database import db

from models.tag import Tag 


class TagController:

    @staticmethod
    @jwt_required()
    def index(tag_id):

        tags = Tag.query.filter_by(
            tag_id=tag_id
        ).all()

        result = []

        for tag in tags:
            result.append({
                'name': tag.name 
            })

        return jsonify(result), 200


    @staticmethod
    @jwt_required()
    def store(tag_id):
        pass 


    @staticmethod
    @jwt_required()
    def update(tag_id):

        tag = Tag.query.get(tag_id)

        if not tag:
            return jsonify({
                "success": False,
                "message": "Tag not found"
            }), 404

        data = request.get_json()

        tag.name = data.get("name", tag.name)

        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Tag updated"
        }), 200

    
    @staticmethod
    @jwt_required()
    def delete(tag_id):

        tag = Tag.query.get(tag_id)

        if not tag:
                return jsonify({
                    'success': False,
                    'message': 'Tag not found'
                }), 404
        else:
            db.session.delete(tag)
            db.session.commit()

            return jsonify({
                'success': True,
                'message': 'Tag deleted'
            }), 200


        