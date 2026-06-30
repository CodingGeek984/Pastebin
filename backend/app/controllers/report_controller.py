from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from config.database import db
from schemas.report_schemas import ReportSchema

from models.report import Report 

class ReportController:
    
    @staticmethod
    @jwt_required()
    def create_report():

        data = request.get_json()
        errors = ReportSchema.validate_create(data)

        if errors:
            return jsonify(errors)

        
        user_id = int(get_jwt_identity())
        paste_id = data.get('paste_id')

        report = Report(
            user_id=user_id,
            paste_id=paste_id,
            reason=data.get('reason'),
            status=data.get('status')
        )

        db.session.add(report)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Report created'
        }), 201


    @staticmethod
    @jwt_required()
    def resolve_report(report_id):

        report = Report.query.get(report_id)
        
        if not report:
            return jsonify({
                'success': False,
                'message': 'Report not found'
            }), 404

        report.status = "resolved"

        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Report resolved'
        }), 200


    @staticmethod
    @jwt_required()
    def reject_report(report_id):
        report = Report.query.get(report_id)

        if not report:
            return jsonify({
                'success': False,
                'message': 'Report not found'
            }), 404
        else:
            report.status = "rejected"
            db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Report rejected'
        }), 200

    @staticmethod
    def get_reports():
        return jsonify([report.to_dict() for report in Report.query.all()]), 200

    @staticmethod
    def get_report(report_id):
        report = Report.query.get(report_id)
        if not report:
            return jsonify({"success": False, "message": "Report not found"}), 404
        return jsonify(report.to_dict()), 200

    @staticmethod
    @jwt_required()
    def delete_report(report_id):
        report = Report.query.get(report_id)
        if not report:
            return jsonify({"success": False, "message": "Report not found"}), 404
        db.session.delete(report)
        db.session.commit()
        return jsonify({"success": True, "message": "Deleted"}), 200



        
