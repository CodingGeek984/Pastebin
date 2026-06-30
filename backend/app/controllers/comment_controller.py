from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from models.comment import Comment 
from models.paste import Paste 
from config.database import db 


class CommentController:

    @staticmethod
    @jwt_required()
    def create_comment():

        user_id = int(get_jwt_identity())

        data = request.get_json()

        paste_id = data.get("paste_id")
        content = data.get("content")

        if not paste_id:
            return jsonify({
                "success": False,
                "message": "Paste ID is required"
            }), 400

        if not content:
            return jsonify({
                'success': False,
                "message": "Content is required"
            }), 400

        paste = Paste.query.get(paste_id)

        if not paste:
            return jsonify({
                'success': False,
                'message': ' Paste not found'
            }), 404

        comment = Comment(
            user_id=user_id,
            paste_id=paste_id,
            content=content
        )

        db.session.add(comment)
        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Comment created"
        }), 201


    @staticmethod
    def get_comments(paste_id): 

        comments = Comment.query.filter_by(
            paste_id=paste_id
        ).all()

        result = []

        for comment in comments:
            result.append({
                "id": comment.id,
               "user_id": comment.user_id,
               "content": comment.content,
               "created_at": comment.created_at 
            })

        return jsonify(result), 200

    @staticmethod
    def get_comment(comment_id):
        comment = Comment.query.get(comment_id)
        if not comment:
            return jsonify({"success": False, "message": "Comment not found"}), 404
            
        return jsonify({
            "id": comment.id,
            "user_id": comment.user_id,
            "content": comment.content,
            "created_at": comment.created_at
        }), 200


    @staticmethod
    @jwt_required()
    def update_comment(comment_id):
        
        user_id = int(get_jwt_identity())

        comment = Comment.query.get(comment_id)

        if not comment:
            return jsonify({
                'success': False,
                'message': 'Access denied'
            }), 404

        if comment.user_id != user_id:
            return jsonify({
                'success': False,
                'message': 'Access denied'
            }), 403 

        data = request.get_json()

        comment.content = data.get('content', comment.content)

        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Comment updated'
        }), 200


    @staticmethod
    @jwt_required()
    def delete_comment(comment_id):

        user_id = int(get_jwt_identity())

        comment = Comment.query.get(comment_id)

        if not comment:
            return jsonify({
                'success': False,
                'message': 'Comment not found'
            }), 404

        if comment.user_id != user_id:
            return jsonify({
                'success': False,
                'message': 'Access denied'
            }), 403

        db.session.delete(comment)
        db.session.commit()

        return jsonify({
            'message': 'Comment deleted'
        }), 200

        
