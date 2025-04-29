# from flask import Flask, render_template, request, redirect, url_for
# from pymongo import MongoClient

# app = Flask(__name__)
# client = MongoClient("mongodb://localhost:27017/")
# db = client['superadmin_dashboard']

# # Home Page - Super Admin Dashboard
# @app.route('/')
# def dashboard():
#     staff = list(db.staff.find())
#     students = list(db.students.find())
#     return render_template("dashboard.html", staff=staff, students=students)

# # Staff Registration
# @app.route('/register_staff', methods=['POST'])
# def register_staff():
#     name = request.form['name']
#     email = request.form['email']
#     db.staff.insert_one({'name': name, 'email': email})
#     return redirect(url_for('dashboard'))

# # Student Registration
# @app.route('/register_student', methods=['POST'])
# def register_student():
#     name = request.form['name']
#     student_id = request.form['student_id']
#     db.students.insert_one({'name': name, 'student_id': student_id})
#     return redirect(url_for('dashboard'))

# if __name__ == '__main__':
#     app.run(debug=True)


from flask import Flask, render_template, request, redirect, url_for, flash
from flask_bcrypt import Bcrypt
from flask_mail import Mail, Message
from pymongo import MongoClient
import random, string, os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = 'supersecretkey'
bcrypt = Bcrypt(app)

# Email Configuration
import smtplib
import os
from dotenv import load_dotenv
from email.message import EmailMessage
from flask_mail import Mail

# Load environment variables from .env file
load_dotenv()

# Email configuration
EMAIL_ADDRESS = os.getenv('MAIL_USERNAME') 
EMAIL_PASSWORD = os.getenv('MAIL_PASSWORD') 
SMTP_SERVER = os.getenv("MAIL_SERVER") 
SMTP_PORT = os.getenv("MAIL_PORT") 
print(f"port  {SMTP_PORT}")
mail = Mail(app)
# Create Email
msg = EmailMessage()
msg['el'] = 'Hello from Python'
msg['priya'] = EMAIL_ADDRESS
msg['To'] = 'hindjai286@gmail.com'  # Replace with actual receiver
msg.set_content('This is a test email sent from Python using Gmail SMTP server.')

# Send Email
with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    smtp.send_message(msg)

print("✅ Email sent successfully!")




# MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client['superadmin_dashboard']

def generate_password(length=8):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def send_email(to, subject, body):
    msg = Message(subject, sender=app.config['MAIL_USERNAME'], recipients=[to])
    msg.body = body
    mail.send(msg)

@app.route('/')
def dashboard():
    staff = list(db.staff.find({}, {"password": 0}))
    students = list(db.students.find({}, {"password": 0}))
    return render_template("dashboard.html", staff=staff, students=students)

@app.route('/register_staff', methods=['POST'])
def register_staff():
    name = request.form['name']
    email = request.form['email']
    password = generate_password()
    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
    db.staff.insert_one({'name': name, 'email': email, 'password': hashed_pw})
    send_email(email, "Staff Registration", f"Hello {name},\nYour login password is: {password}")
    flash('Staff registered and email sent.')
    return redirect(url_for('dashboard'))

@app.route('/register_student', methods=['POST'])
def register_student():
    name = request.form['name']
    student_id = request.form['student_id']
    email = request.form['email']
    password = generate_password()
    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
    db.students.insert_one({'name': name, 'student_id': student_id, 'email': email, 'password': hashed_pw})
    send_email(email, "Student Registration", f"Hello {name},\nYour login password is: {password}")
    flash('Student registered and email sent.')
    return redirect(url_for('dashboard'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form['role']
        email = request.form['email']
        password = request.form['password']
        collection = db.staff if role == 'staff' else db.students
        user = collection.find_one({'email': email})
        if user and bcrypt.check_password_hash(user['password'], password):
            flash(f'Login successful as {role.capitalize()}!')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials.')
    return render_template("login.html")
# email = request.form.get('email')  # this returns None instead of raising KeyError
# email = request.form['email']
# print(request.form)

if __name__ == '__main__':
    app.run(debug=True)
