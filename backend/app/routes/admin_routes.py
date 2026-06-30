# pyrefly: ignore [missing-import]
from flask import Blueprint
from controllers.admin_controller import AdminController

admin_bp = Blueprint("admin", __name__)

admin_bp.route(
    "/dashboard",
    methods=["GET"]
)(AdminController.dashboard)

admin_bp.route(
    "/users/<int:user_id>/ban",
    methods=["POST"]
)(AdminController.ban_user)

admin_bp.route(
    "/users/<int:user_id>/unban",
    methods=["POST"]
)(AdminController.unban_user)

admin_bp.route(
    "/<int:paste_id>",
    methods=["DELETE"]
)(AdminController.deletePaste)

admin_bp.route(
    "/comments/<int:comment_id>",
    methods=["DELETE"]
)(AdminController.delete_comment)

admin_bp.route(
    "/reports/<int:report_id>",
    methods=["DELETE"]
)(AdminController.delete_report)