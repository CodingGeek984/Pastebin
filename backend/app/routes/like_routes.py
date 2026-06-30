from flask import Blueprint
from controllers.like_controller import LikeController

like_bp = Blueprint("likes", __name__)

like_bp.route(
    "/<int:paste_id>",
    methods=["POST"]
)(LikeController.like)

like_bp.route(
    "/<int:paste_id>",
    methods=["DELETE"]
)(LikeController.unlike)

like_bp.route(
    "/<int:paste_id>",
    methods=["GET"]
)(LikeController.getLikes)