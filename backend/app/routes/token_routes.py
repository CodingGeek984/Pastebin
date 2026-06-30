from flask import Blueprint

from controllers.api_token_controller import ApiTokenController

token_bp = Blueprint(
    "tokens",
    __name__
)

token_bp.route(
    "/",
    methods=["POST"]
)(ApiTokenController.create_token)

token_bp.route(
    "/",
    methods=["GET"]
)(ApiTokenController.get_tokens)

token_bp.route(
    "/<int:token_id>",
    methods=["GET"]
)(ApiTokenController.get_token)

token_bp.route(
    "/<int:token_id>/regenerate",
    methods=["PATCH"]
)(ApiTokenController.regenerate_token)

token_bp.route(
    "/<int:token_id>",
    methods=["DELETE"]
)(ApiTokenController.delete_token)