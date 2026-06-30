from flask import Blueprint
from controllers.tag_controller import TagController

tag_bp = Blueprint("tags", __name__)

tag_bp.route(
    "/",
    methods=["GET"]
)(TagController.index)

tag_bp.route(
    "/<int:tag_id>",
    methods=["GET"]
)(TagController.index)

tag_bp.route(
    "/",
    methods=["POST"]
)(TagController.store)

tag_bp.route(
    "/<int:tag_id>",
    methods=["PUT"]
)(TagController.update)

tag_bp.route(
    "/<int:tag_id>",
    methods=["DELETE"]
)(TagController.delete)

