from flask import Blueprint

from controllers.paste_controller import PasteController

paste_bp = Blueprint(
    "pastes",
    __name__
)

paste_bp.route(
    "/",
    methods=["GET"]
)(PasteController.get_pastes)

paste_bp.route(
    "/<int:paste_id>",
    methods=["GET"]
)(PasteController.get_paste)

paste_bp.route(
    "/<int:paste_id>/view",
    methods=["POST"]
)(PasteController.increment_views)

paste_bp.route(
    "/",
    methods=["POST"]
)(PasteController.create_paste)

paste_bp.route(
    "/<int:paste_id>",
    methods=["PUT"]
)(PasteController.update_paste)

paste_bp.route(
    "/<int:paste_id>",
    methods=["DELETE"]
)(PasteController.delete_paste)
