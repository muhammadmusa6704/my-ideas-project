from flask import Flask

def create_app():
    app = Flask(__name__)
    app.secret_key = "supersecretkey"  # Needed for session

    # Import and register blueprint
    from .routes import routes
    app.register_blueprint(routes)

    return app
