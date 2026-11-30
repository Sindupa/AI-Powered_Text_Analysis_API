from flask import Flask
from app.database import init_db


def create_app():

    app = Flask(__name__)

    app.config["MAX_CONTENT_LENGTH"] = 64 * 1024

    @app.errorhandler(413)
    def request_too_large(error):
        return {
            "error": "Request body is too large"
        }, 413

    init_db()

    from app.routes import main
    app.register_blueprint(main)
    

    return app

