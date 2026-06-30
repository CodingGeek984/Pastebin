from flask import Blueprint
from controllers.search_controller import SearchController

search_bp = Blueprint("search", __name__)

search_bp.route("/", methods=["GET"])(SearchController.search)
search_bp.route("/tag", methods=["GET"])(SearchController.search_by_tag)
search_bp.route("/syntax", methods=["GET"])(SearchController.search_by_syntax)
