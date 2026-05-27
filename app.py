import os

import json

import base64

from PIL import Image

from io import BytesIO

import random
from flask import Flask
from flask import render_template
from flask import request
from flask import redirect

from utils.database import DB
from utils.database import Student
from utils.database import Attendance

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

# =========================
# DATABASE CONFIG
# =========================

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

app.config['SECRET_KEY'] = 'supersecretkey'

DB.init_app(app)

# =========================
# CREATE DATABASE
# =========================

with app.app_context():

    DB.create_all()

# =========================
# HOME PAGE
# =========================

@app.route("/")
def home():

    total_students = Student.query.count()

    total_attendance = Attendance.query.count()

    return render_template(
        "index.html",
        total_students=total_students,
        total_attendance=total_attendance
    )

# =========================
# REGISTER PAGE
# =========================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name")

        roll_number = request.form.get("roll_number")

        department = request.form.get("department")

        email = request.form.get("email")

        phone = request.form.get("phone")

        phone_verified = request.form.get("phone_verified")

        # CHECK EXISTING STUDENT

        existing_student = Student.query.filter_by(
            roll_number=roll_number
        ).first()

        if existing_student:

            return "Roll Number Already Exists!"

        # SAVE STUDENT

        student = Student(

            name=name,

            roll_number=roll_number,

            department=department,

            email=email,

            phone=phone,

            phone_verified=True if phone_verified == "true" else False,

            total_images=0
        )

        DB.session.add(student)

        DB.session.commit()

        return redirect("/")

    return render_template("register.html")

# =========================
# ATTENDANCE PAGE
# =========================

@app.route("/attendance")
def attendance():

    return render_template("attendance.html")

# =========================
# STAFF DASHBOARD
# =========================

@app.route("/staff")
def staff_dashboard():

    total_students = Student.query.count()

    return render_template(
        "staff_dashboard.html",
        total_students=total_students
    )

# =========================
# HOD DASHBOARD
# =========================

@app.route("/hod")
def hod_dashboard():

    total_students = Student.query.count()

    total_attendance = Attendance.query.count()

    return render_template(
        "hod_dashboard.html",
        total_students=total_students,
        total_attendance=total_attendance
    )

# =========================
# PRINCIPAL DASHBOARD
# =========================

@app.route("/principal")
def principal_dashboard():

    total_students = Student.query.count()

    total_attendance = Attendance.query.count()

    return render_template(
        "principal_dashboard.html",
        total_students=total_students,
        total_attendance=total_attendance
    )

# =========================
# RUN APP
# =========================

if __name__ == "__main__":

    app.run(debug=True)