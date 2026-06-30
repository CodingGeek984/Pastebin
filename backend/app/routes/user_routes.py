from flask import Blueprint
from controllers.user_controller import UserController

user_bp = Blueprint("user", __name__)

user_bp.route("/<int:id>", methods=["GET"])(UserController.show)
user_bp.route("/<int:id>", methods=["PUT"])(UserController.update)
user_bp.route("/<int:id>", methods=["DELETE"])(UserController.delete)
user_bp.route("/pastes/<int:paste_id>", methods=["GET"])(UserController.myPasted)
