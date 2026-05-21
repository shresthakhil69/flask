from flask import Flask
from app.routes.auth_route import Authroutes
from app.routes.home_route import Homeroutes
def create_app():
    app=Flask(__name__)

    authroutes= Authroutes()
    app.register_blueprint(authroutes.register())
    homeroutes=Homeroutes()
    app.register_blueprint(homeroutes.register())
    return app