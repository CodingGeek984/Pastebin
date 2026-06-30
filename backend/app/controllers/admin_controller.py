from flask import jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from config.database import db

from models.report import Report
from models.user import User 
from models.paste import Paste 

class AdminController:

    @staticmethod
    @jwt_required()
    def dashboard():
        return jsonify({
            "users": User.query.count(),
            "pastes": Paste.query.count(),
            "reports": Report.query.count()
        }), 200


    @staticmethod
    @jwt_required()
    def deletePaste(paste_id):
        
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
            'success': True,
            'message': 'Paste deleted'
        }), 200
        


    @staticmethod
    @jwt_required()
    def ban_user(user_id):
        
        user = User.query.get(user_id)

        if not user:
            return jsonify({
                'success': False,
                'message': 'User not found'
            }), 404
        
        user.is_banned = True
        db.session.commit()

        return jsonify({
            'message': 'User banned',
            'success': True
        }), 200

    
    @staticmethod 
    @jwt_required()
    def unban_user(user_id):

        user = User.query.get(user_id)

        if not user:
            return jsonify({
                'success': False,
                'message': 'User not found'
            }), 404

        user.is_banned = False
        db.session.commit()

        return jsonify({
            'message': 'User unbanned',
            'success': True 
        }), 200

    
    @staticmethod 
    @jwt_required()
    def reports(report_id):
        
        reports = Report.query.all()
        return jsonify([report.to_dict() for report in reports]), 200

    
    @staticmethod
    def delete_comment(comment_id):
        return jsonify({"message": "Comment deleted"}), 200

    @staticmethod
    def delete_report(report_id):
        return jsonify({"message": "Report deleted"}), 200
