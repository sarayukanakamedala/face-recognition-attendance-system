from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import jsonify

from utils.database import DB
from utils.database import Staff
from utils.database import Attendance

import os
import json

from datetime import datetime

app = Flask(__name__)

# =========================
# APP CONFIG
# =========================

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

app.config['SECRET_KEY'] = 'supersecretkey'

app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

# =========================
# INIT DATABASE
# =========================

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

    total_staffs = Staff.query.count()

    total_attendance = Attendance.query.count()

    return render_template(

        "index.html",

        total_staffs=total_staffs,

        total_attendance=total_attendance
    )

# =========================
# SAVE TEMP IMAGE
# =========================

@app.route("/save_temp_image", methods=["POST"])
def save_temp_image():

    image = request.files["image"]

    timestamp = datetime.now().strftime(
        "%Y%m%d%H%M%S%f"
    )

    filename = f"{timestamp}.jpg"

    temp_folder = "temp_uploads"

    os.makedirs(
        temp_folder,
        exist_ok=True
    )

    image_path = os.path.join(
        temp_folder,
        filename
    )

    image.save(image_path)

    return jsonify({

        "success": True,

        "image_path": image_path
    })

# =========================
# REGISTER STAFF
# =========================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        # =========================
        # FORM DATA
        # =========================

        name = request.form.get("name")

        employee_id = request.form.get(
            "employee_id"
        )

        department = request.form.get(
            "department"
        )

        email = request.form.get("email")

        phone = request.form.get("phone")

        phone_verified = request.form.get(
            "phone_verified"
        )

        captured_images = request.form.get(
            "captured_images"
        )

        # =========================
        # CHECK EXISTING STAFF
        # =========================

        existing_staff = Staff.query.filter_by(
            employee_id=employee_id
        ).first()

        if existing_staff:

            return "Employee ID Already Exists!"

        # =========================
        # CREATE STAFF
        # =========================

        new_staff = Staff(

            name=name,

            employee_id=employee_id,

            department=department,

            email=email,

            phone=phone,

            phone_verified=True
                if phone_verified == "true"
                else False,

            total_images=0
        )

        DB.session.add(new_staff)

        DB.session.commit()

        # =========================
        # CREATE DATASET FOLDER
        # =========================

        staff_folder = os.path.join(
            "dataset",
            employee_id
        )

        os.makedirs(
            staff_folder,
            exist_ok=True
        )

        # =========================
        # MOVE TEMP IMAGES
        # =========================

        image_paths = json.loads(
            captured_images
        )

        for index, temp_path in enumerate(
            image_paths
        ):

            new_image_path = os.path.join(

                staff_folder,

                f"img{index+1}.jpg"
            )

            os.rename(
                temp_path,
                new_image_path
            )

        # =========================
        # UPDATE IMAGE COUNT
        # =========================

        new_staff.total_images = len(
            image_paths
        )

        DB.session.commit()

        return redirect("/")

    return render_template(
        "register.html"
    )

# =========================
# ATTENDANCE PAGE
# =========================

@app.route("/attendance")
def attendance():

    return render_template(
        "attendance.html"
    )

# =========================
# STAFF DASHBOARD
# =========================

@app.route("/staff")
def staff_dashboard():

    total_staffs = Staff.query.count()

    return render_template(

        "staff_dashboard.html",

        total_staffs=total_staffs
    )

# =========================
# HOD DASHBOARD
# =========================

@app.route("/hod")
def hod_dashboard():

    total_staffs = Staff.query.count()

    total_attendance = Attendance.query.count()

    return render_template(

        "hod_dashboard.html",

        total_staffs=total_staffs,

        total_attendance=total_attendance
    )

# =========================
# PRINCIPAL DASHBOARD
# =========================

@app.route("/principal")
def principal_dashboard():

    total_staffs = Staff.query.count()

    total_attendance = Attendance.query.count()

    return render_template(

        "principal_dashboard.html",

        total_staffs=total_staffs,

        total_attendance=total_attendance
    )

# =========================
# RUN APP
# =========================

if __name__ == "__main__":

    app.run(debug=True)