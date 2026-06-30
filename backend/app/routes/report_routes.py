from flask import Blueprint
from controllers.report_controller import ReportController

report_bp = Blueprint("reports", __name__)

report_bp.route(
    "/",
    methods=["GET"]
)(ReportController.get_reports)

report_bp.route(
    "/<int:report_id>",
    methods=["GET"]
)(ReportController.get_report)

report_bp.route(
    "/",
    methods=["POST"]
)(ReportController.create_report)

report_bp.route(
    "/<int:report_id>/resolve",
    methods=["PATCH"]
)(ReportController.resolve_report)

report_bp.route(
    "/<int:report_id>/reject",
    methods=["PATCH"]
)(ReportController.reject_report)

report_bp.route(
    "/<int:report_id>",
    methods=["DELETE"]
)(ReportController.delete_report)