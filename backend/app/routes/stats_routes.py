from flask import Blueprint
from controllers.stats_controller import StatsController

stats_bp = Blueprint("stats", __name__)

stats_bp.route(
    "/dashboard",
    methods=["GET"]
)(StatsController.dashboard)

stats_bp.route(
    "/top-pastes",
    methods=["GET"]
)(StatsController.top_pastes)

stats_bp.route(
    "/top-users",
    methods=["GET"]
)(StatsController.top_users)

stats_bp.route(
    "/recent-pastes",
    methods=["GET"]
)(StatsController.recent_pastes)
