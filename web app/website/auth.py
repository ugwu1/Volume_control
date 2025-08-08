
from flask import Blueprint, render_template, request, flash, redirect, url_for

auths = Blueprint("auths", __name__)

@auths.route("/login",methods=["GET", "POST"])
def login():
    return render_template("login.html")

@auths.route("/logout")
def logout():
    return "<p>logout</p>"

@auths.route("/sign_up",methods= ["GET", "POST"])
def sign_up():
    if request.method == "POST":
        email = request.form.get("email")
        firstName = request.form.get("firstName")
        password1 = request.form.get("password1")
        password2 = request.form.get("password2")

        if len(email)< 4:
            flash("email must be greater than 3 character", category="error")
        elif len(firstName)< 2:
            flash("firstName must be greater than 1 character", category="error")

        elif password1 != password2:
            flash("Passwords don't match", category="error")


        elif len(password1)< 7:
            flash("password must be at least 7 character", category="error ")
        else:
            flash("accont created", category="success")



    return render_template("sign_up.html")
