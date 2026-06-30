from flask import jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from config.database import db

import secrets 
from models.ApiToken import ApiToken

class ApiTokenController:

    @staticmethod
    @jwt_required()
    def create_token():

        while True:

            token = secrets.token_hex(32)

            exists = ApiToken.query.filter_by(
                token=token
            ).first()

            if not exists:
                break 

            apiToken = ApiToken(
                token=token,
                user_id=get_jwt_identity
            )

            db.session.add(apiToken)
            db.session.commit()

            return jsonify({
                'success': True,
                'token': token 
            }), 201


    @staticmethod
    @jwt_required()
    def get_tokens(token_id):

        tokens = ApiToken.query.all()
        result = []

        for token in tokens:
            result.append({
                "user_id": token.user_id,
                "name": token.name,
                "token": token.token,
                "last_used_at": token.last_used_at
            })

        return jsonify(
            result
        ), 200


    @staticmethod
    @jwt_required()
    def get_token(token_id):

        token = ApiToken.query.get(token_id)
        user_id = get_jwt_identity()

        if not token:
            return jsonify({
                'message': 'Token not found'
            }), 404

        if token.user_id != user_id:
            return jsonify({
                'success': False,
                'message': 'Access denied'
            }), 403

        db.session.add(token)
        db.session.commit()

        return jsonify({
            'token': token,
            'success': True 
        }), 200


    @staticmethod
    @jwt_required()
    def regenerate_token(token_id):

        token = ApiToken.query.get(token_id)

        while True:
            
            new_token = secrets.token_hex(32)

            exists = ApiToken.query.filter_by(
                new_token=new_token
            ).first()

            if not exists:
                break 

        token.token = new_token 
        db.session.commit()

    
    @staticmethod
    @jwt_required()
    def delete_token(token_id):

        token = ApiToken.query.get(token_id)
        user_id = get_jwt_identity()

        if not token:
            return jsonify({
                'message': 'Token not found'
            }), 404

        if token.user_id != user_id:
            return jsonify({
                'success': False,
                'message': 'Access denied'
            }), 403

        db.session.delete(token)
        db.session.commit()

        return jsonify({
            'message': 'Token deleted',
            'success': True 
        }), 200


        