from flask import Blueprint
from app.controller.home_controller import Homecontroller
class Homeroutes:
    def __init__(self):
        self.bp=Blueprint("home",__name__)
        self.controller=Homecontroller()

    def register(self):
        self.bp.route("/home",methods=["GET", "POST"]) (
            self.controller.home
        )
        self.bp.route("/register", methods=["GET","POST"])(
            self.controller.register
        )
        return self.bp