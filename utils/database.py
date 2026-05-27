from flask_sqlalchemy import SQLAlchemy

DB = SQLAlchemy()

# =========================
# STUDENT TABLE
# =========================

class Student(DB.Model):

    id = DB.Column(DB.Integer, primary_key=True)

    name = DB.Column(DB.String(100), nullable=False)

    roll_number = DB.Column(
        DB.String(30),
        unique=True,
        nullable=False
    )

    department = DB.Column(DB.String(50))

    email = DB.Column(
        DB.String(100),
        unique=True
    )

    phone = DB.Column(DB.String(20))

    phone_verified = DB.Column(
    DB.Boolean,
    default=False
    )
    
    email_verified = DB.Column(
        DB.Boolean,
        default=False
    )

    status = DB.Column(
        DB.String(20),
        default="active"
    )

    total_images = DB.Column(
        DB.Integer,
        default=0
    )

# =========================
# ATTENDANCE TABLE
# =========================

class Attendance(DB.Model):

    id = DB.Column(DB.Integer, primary_key=True)

    roll_number = DB.Column(DB.String(30))

    name = DB.Column(DB.String(100))

    date = DB.Column(DB.String(30))

    time = DB.Column(DB.String(30))

# =========================
# ADMIN TABLE
# =========================

class Admin(DB.Model):

    id = DB.Column(DB.Integer, primary_key=True)

    username = DB.Column(
        DB.String(100),
        unique=True
    )

    password = DB.Column(DB.String(200))

    role = DB.Column(DB.String(30))

    email = DB.Column(DB.String(100))

# =========================
# OTP TABLE
# =========================

class OTP(DB.Model):

    id = DB.Column(DB.Integer, primary_key=True)

    email = DB.Column(DB.String(100))

    otp = DB.Column(DB.String(10))

    verified = DB.Column(
        DB.Boolean,
        default=False
    )