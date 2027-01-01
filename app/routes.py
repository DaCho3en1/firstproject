from flask import Blueprint

main_bp = Blueprint("main", __name__)

@main_bp.route("/debug-db-uri")
def debug_db_uri():
    from flask import current_app
    return {"db_uri": current_app.config["SQLALCHEMY_DATABASE_URI"]}

@main_bp.route("/health", methods=["GET"])
def health():
    return {"status": "ok"}