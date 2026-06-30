from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from models.comment import Comment 
from models.paste import Paste 
from models.report import Report 
from config.database import db 


class PasteController:

    @staticmethod
    def get_pastes():
        only_mine = request.args.get("mine") == "1"
        query = Paste.query

        if only_mine:
            try:
                from flask_jwt_extended import verify_jwt_in_request
                verify_jwt_in_request()
                query = query.filter_by(user_id=int(get_jwt_identity()))
            except Exception:
                return jsonify({"success": False, "message": "Authorization required"}), 401
        else:
            query = query.filter_by(visibility="public")

        pastes = query.order_by(Paste.created_at.desc()).all()
        return jsonify([paste.to_dict() for paste in pastes]), 200
        

    @staticmethod
    @jwt_required()
    def create_paste():

        user_id = int(get_jwt_identity())

        data = request.get_json()

        title = data.get("title")
        content = data.get("content")
        syntax = data.get("syntax", "plain")
        visibility = data.get("visibility", "public")
        password = data.get("password")
        views = data.get("views", 0)

        if not title or not content:
            return jsonify({
                'success': False,
                'message': 'Title and content are required'
            }), 400

        paste = Paste(
            user_id=user_id,
            title=title,
            content=content,
            syntax=syntax,
            visibility=visibility,
            password=password,
            views=views
        )

        db.session.add(paste)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Paste created',
            'paste': paste.to_dict()
        }), 201


    @staticmethod
    def get_paste(paste_id):

        paste = Paste.query.get(paste_id)

        if not paste:
            return jsonify({
                'success': False,
                'message': 'Paste not found'
            }), 404

        return jsonify({
            'success': True,
            'paste': {
                'user_id': paste.user_id,
                'title': paste.title,
                'content': paste.content,
                'syntax': paste.syntax,
                'visibility': paste.visibility,
                'is_protected': bool(paste.password),
                'views': paste.views
            }
        }), 200


    @staticmethod
    @jwt_required()
    def update_paste(paste_id):

        user_id = int(get_jwt_identity())

        paste = Paste.query.get(paste_id)

        if not paste:
            return jsonify({
                'success': False,
                'message': 'Access denied'
            }), 404

        if paste.user_id != user_id:
            return jsonify({
                'success': False,
                'message': 'Access denied'
            }), 403

        data = request.get_json()

        paste.title = data.get("title", paste.title)
        paste.content = data.get("content", paste.content)
        paste.syntax = data.get("syntax", paste.syntax)
        paste.visibility = data.get("visibility", paste.visibility)
        paste.password = data.get("password", paste.password)
        
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Paste updated',
            'paste': paste.to_dict()
        }), 200


    @staticmethod
    @jwt_required()
    def delete_paste(paste_id):

        user_id = int(get_jwt_identity())

        paste = Paste.query.get(paste_id)

        if not paste:
            return jsonify({
                'success': False,
                'message': 'Paste not found'
            }), 404

        if paste.user_id != user_id:
            return jsonify({
                'success': False,
                'message': 'Access denied'
            }), 403

        db.session.delete(paste)
        db.session.commit()

        return jsonify({
            'message': 'Paste deleted'
        }), 200


    @staticmethod
    def increment_views(paste_id):
        paste = Paste.query.get(paste_id)
        if not paste:
            return jsonify({"success": False, "message": "Paste not found"}), 404

        paste.views += 1
        db.session.commit()
        return jsonify({"success": True, "views": paste.views}), 200
