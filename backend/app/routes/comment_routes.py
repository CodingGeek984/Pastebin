from flask import Blueprint
from controllers.comment_controller import CommentController

comment_bp = Blueprint("comments", __name__)

comment_bp.route(
    "/",
    methods=["POST"]
)(CommentController.create_comment)

comment_bp.route(
    "/paste/<int:paste_id>",
    methods=["GET"]
)(CommentController.get_comments)

comment_bp.route(
    "/<int:comment_id>",
    methods=["GET"]
)(CommentController.get_comment)

comment_bp.route(
    "/<int:comment_id>",
    methods=["PUT"]
)(CommentController.update_comment)

comment_bp.route(
    "/<int:comment_id>",
    methods=["DELETE"]
)(CommentController.delete_comment)
