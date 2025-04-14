from flask import Blueprint, jsonify, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime


auth = Blueprint("auth", __name__)

@auth.route("/register", methods=["GET", "POST"])
def register():
    from models.database import mongo  # Ensure `mongo` is properly imported from your setup
    if request.method == "POST":
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        dob = request.form.get("dob")
        email = request.form.get("email")
        mobile = request.form.get("mobile")
        username = request.form.get("username")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        # Check for existing user
        existing_user = mongo.db.students.find_one({"username": username})

        if existing_user:
            flash("Username already exists. Try a different one.", "danger")
            return redirect(url_for("auth.register"))

        if password != confirm_password:
            flash("Passwords do not match!", "warning")
            return redirect(url_for("auth.register"))

        # Save user to DB
        mongo.db.students.insert_one({
            "first_name": first_name,
            "last_name": last_name,
            "dob": dob,
            "email": email,
            "mobile": mobile,
            "username": username,
            "password": password
        })

        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")




# User Login
# @auth.route("/login", methods=["GET", "POST"])
# def login():
#     from models.database import mongo
#     if request.method == "POST":
#         username = request.form.get("username")
#         password = request.form.get("password")

#         user = mongo.db.students.find_one({"username": username})
#         print(username)
#         print(password)
#         print(check_password_hash(user["password"], password))
#         if user and check_password_hash(user["password"], password):
#             print(user["password"])
#             session["username"] = username
#             return redirect(url_for("dashboard"))

#         flash("Invalid username or password!")
#         return redirect(url_for("auth.login"))

#     return render_template("login.html")

@auth.route("/login", methods=["GET", "POST"])
def login(): 
    from models.database import mongo 
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = mongo.db.students.find_one({"username": username})

        if user and user["password"] == password:
            session["username"] = username  # Save session if needed
            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))  # <- check if route name is correct

        flash("Invalid username or password", "danger")
        return redirect(url_for("auth.login"))

    return render_template("login.html")


# Logout User
@auth.route("/logout")
def logout():
    session.pop("username", None)
    flash("Logged out successfully!")
    return redirect(url_for("index"))

