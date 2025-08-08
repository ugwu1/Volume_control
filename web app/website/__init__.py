from flask import Flask

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "Spyno@065"

    from .views import views
    from .auth import auths

    app.register_blueprint(views,url_perfix = "/")
    app.register_blueprint(auths,url_perfix = "/")



    return app


