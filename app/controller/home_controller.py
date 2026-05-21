from flask import render_template
class Homecontroller:
    def home(self):
        return render_template("home.html")
    def register(self):
        return render_template("register.html")