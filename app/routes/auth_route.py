from flask import Blueprint
from app.controller.auth_controller import Authecontroller
class Authroutes:
    def __init__(self):
        self.bp=Blueprint("auth",__name__)
        self.controller=Authecontroller()

    def register(self):
        self.bp.route("/login",methods=["GET", "POST"]) (
            self.controller.login
        )
    
        self.bp.route("/register", methods=["GET","POST"])(
            self.controller.register
        )
        return self.bp