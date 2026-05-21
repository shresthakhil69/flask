from flask import render_template
class Authecontroller:
    def login(self):
        return render_template("login.html")

    def register(self):
        return render_template("register.html")