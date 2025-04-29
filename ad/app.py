
# # from flask import Flask, render_template, redirect, request, session, url_for, flash
# # from werkzeug.security import generate_password_hash, check_password_hash

# # app = Flask(__name__)
# # app.secret_key = 'supersecretkey'

# # # Mock database
# # users = {}

# # @app.route('/')
# # def home():
# #     return redirect(url_for('login'))

# # @app.route('/login', methods=['GET', 'POST'])
# # def login():
# #     if request.method == 'POST':
# #         email = request.form['email']
# #         password = request.form['password']

# #         user = users.get(email)
# #         if user and check_password_hash(user['password'], password):
# #             session['user'] = email
# #             return redirect(url_for('dashboard'))
# #         flash('Invalid email or password')
# #     return render_template('login.html')

# # @app.route('/register', methods=['GET', 'POST'])
# # def register():
# #     if request.method == 'POST':
# #         name = request.form['name']
# #         email = request.form['email']
# #         password = generate_password_hash(request.form['password'])

# #         if email in users:
# #             flash('Email already registered.')
# #         else:
# #             users[email] = {'name': name, 'password': password}
# #             flash('Registered successfully. Please login.')
# #             return redirect(url_for('login'))

# #     return render_template('register.html')

# # @app.route('/dashboard')
# # def dashboard():
# #     if 'user' not in session:
# #         return redirect(url_for('login'))
# #     return render_template('dashboard.html', user=users[session['user']]['name'])

# # @app.route('/register_staff', methods=['GET', 'POST'])
# # def register_staff():
# #     if request.method == 'POST':
# #         name = request.form['name']
# #         email = request.form['email']
# #         password = request.form['password']
# #         # Save to DB
# #         flash('Staff registered successfully!')
# #         return redirect(url_for('dashboard'))
# #     return render_template('register_staff.html')

# # @app.route('/register_student', methods=['GET', 'POST'])
# # def register_student():
# #     if 'staff_id' not in session:
# #         return redirect(url_for('login'))  # Staff login required

# #     if request.method == 'POST':
# #         name = request.form['name']
# #         roll = request.form['roll']
# #         email = request.form['email']
# #         # Save student under logged-in staff
# #         flash('Student registered successfully!')
# #         return redirect(url_for('dashboard'))
# #     return render_template('register_student.html')

# # @app.route('/register_student', methods=['GET', 'POST'])
# # def register_student():
# #     if 'staff_id' not in session:
# #         return redirect(url_for('login'))  # Staff login required

# #     if request.method == 'POST':
# #         name = request.form['name']
# #         roll = request.form['roll']
# #         email = request.form['email']
# #         # Save student under logged-in staff
# #         flash('Student registered successfully!')
# #         return redirect(url_for('dashboard'))
# #     return render_template('register_student.html')

# # @app.route('/register_student', methods=['GET', 'POST'])
# # def register_student():
# #     if 'staff_id' not in session:
# #         return redirect(url_for('login'))  # Staff login required

# #     if request.method == 'POST':
# #         name = request.form['name']
# #         roll = request.form['roll']
# #         email = request.form['email']
# #         # Save student under logged-in staff
# #         flash('Student registered successfully!')
# #         return redirect(url_for('dashboard'))
# #     return render_template('register_student.html')


# # @app.route('/logout')
# # def logout():
# #     session.clear()
# #     return redirect(url_for('login'))

# # if __name__ == '__main__':
# #     app.run(debug=True)


# from flask import Flask, render_template, redirect, request, session, url_for, flash
# from werkzeug.security import generate_password_hash, check_password_hash
# from pymongo import MongoClient

# app = Flask(__name__)
# app.secret_key = 'supersecretkey'

# # MongoDB setup
# client = MongoClient('mongodb://localhost:27017/')
# db = client['admin_dashboard']
# users_collection = db['users']
# staff_collection = db['staff']
# students_collection = db['students']

# # Mock database
# users = {}

# @app.route('/')
# def home():
#     return redirect(url_for('login'))

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         email = request.form['email']
#         password = request.form['password']

#         user = users.get(email)
#         if user and check_password_hash(user['password'], password):
#             session['user'] = email
#             return redirect(url_for('dashboard'))
#         flash('Invalid email or password')
#     return render_template('login.html')

# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         name = request.form['name']
#         email = request.form['email']
#         password = generate_password_hash(request.form['password'])

#         if email in users:
#             flash('Email already registered.')
#         else:
#             users[email] = {'name': name, 'password': password}
#             flash('Registered successfully. Please login.')
#             return redirect(url_for('login'))

#     return render_template('register.html')

# @app.route('/dashboard')
# def dashboard():
#     if 'user' not in session:
#         return redirect(url_for('login'))
#     return render_template('dashboard.html', user=users[session['user']]['name'])

# @app.route('/register_staff', methods=['GET', 'POST'])
# def register_staff():
#     if request.method == 'POST':
#         name = request.form['name']
#         email = request.form['email']
#         password = request.form['password']
#         # Save to DB
#         flash('Staff registered successfully!')
#         return redirect(url_for('dashboard'))
#     return render_template('register_staff.html')

# @app.route('/register_student', methods=['GET', 'POST'])
# def register_student():
#     if 'user' not in session:
#         return redirect(url_for('login'))  # Staff login required

#     if request.method == 'POST':
#         name = request.form['name']
#         roll = request.form['roll']
#         email = request.form['email']
#         # Save student under logged-in staff
#         flash('Student registered successfully!')
#         return redirect(url_for('dashboard'))
#     return render_template('register_student.html')

# @app.route('/logout')
# def logout():
#     session.clear()
#     return redirect(url_for('login'))

# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, render_template, redirect, request, session, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from pymongo import MongoClient
from bson.objectid import ObjectId
from flask import Response
from my_camera import VideoCamera


app = Flask(__name__)
app.secret_key = 'supersecretkey'

# MongoDB setup
client = MongoClient('mongodb://localhost:27017/')
db = client['admin_dashboard']
users_collection = db['users']
staff_collection = db['staff']
students_collection = db['students']

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = users_collection.find_one({'email': email})
        if user and check_password_hash(user['password'], password):
            session['user'] = email
            return redirect(url_for('dashboard'))
        flash('Invalid email or password')
    return render_template('login.html')

# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         name = request.form['name']
#         email = request.form['email']
#         password = generate_password_hash(request.form['password'])

#         if users_collection.find_one({'email': email}):
#             flash('Email already registered.')
#         else:
#             users_collection.insert_one({'name': name, 'email': email, 'password': password})
#             flash('Registered successfully. Please login.')
#             return redirect(url_for('login'))

#     return render_template('register.html')
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])

        if users_collection.find_one({'email': email}):
            flash('Email already registered.')
        else:
            try:
                users_collection.insert_one({'name': name, 'email': email, 'password': password})
                print("✅ User inserted:", email)
                flash('Registered successfully. Please login.')
                return redirect(url_for('login'))
            except Exception as e:
                print("❌ Error inserting user:", e)
                flash('Something went wrong. Please try again.')

    return render_template('register.html')

# @app.route('/dashboard')
# def dashboard():
#     if 'user' not in session:
#         return redirect(url_for('login'))
#     user = users_collection.find_one({'email': session['user']})
#     return render_template('dashboard.html', user=user['name'])

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))

    user = users_collection.find_one({'email': session['user']})
    
    # Fetch recent attendance records
    attendance_collection = db['attendance']
    recent_attendance = list(attendance_collection.find().sort('date', -1).limit(5))  # latest 5 records

    return render_template('dashboard.html', user=user['name'], attendance=recent_attendance)


@app.route('/register_staff', methods=['GET', 'POST'])
def register_staff():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])

        if staff_collection.find_one({'email': email}):
            flash('Staff already registered.')
        else:
            staff_collection.insert_one({'name': name, 'email': email, 'password': password})
            flash('Staff registered successfully!')
        return redirect(url_for('dashboard'))
    return render_template('register_staff.html')
@app.route('/mark_attendance', methods=['GET', 'POST'])
def mark_attendance():
    if 'user' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        student_email = request.form['email']
        date = request.form['date']

        attendance = db['attendance']
        attendance.insert_one({
            'email': student_email,
            'date': date,
            'marked_by': session['user']
        })
        flash("Attendance marked.")
        return redirect(url_for('dashboard'))

    return render_template('mark_attendance.html')

# @app.route('/register_student', methods=['GET', 'POST'])
# def register_student():
#     if 'user' not in session:
#         return redirect(url_for('login'))  # Only logged-in user can register student

#     staff_email = session['user']

#     if request.method == 'POST':
#         name = request.form['name']
#         roll = request.form['roll']
#         email = request.form['email']

#         if students_collection.find_one({'email': email}):
#             flash('Student already registered.')
#         else:
#             students_collection.insert_one({
#                 'name': name,
#                 'roll': roll,
#                 'email': email,
#                 'registered_by': staff_email
#             })
#             flash('Student registered successfully!')
#         return redirect(url_for('dashboard'))
#     return render_template('register_student.html')
@app.route('/register_student', methods=['GET', 'POST'])
def register_student():
    if 'user' not in session:
        return redirect(url_for('login'))

    staff_email = session['user']

    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        email = request.form['email']

        if students_collection.find_one({'email': email}):
            flash('Student already registered.')
        else:
            try:
                students_collection.insert_one({
                    'name': name,
                    'roll': roll,
                    'email': email,
                    'registered_by': staff_email
                })
                print("✅ Student inserted:", email)
            except Exception as e:
                print("❌ Error inserting student:", e)
            flash('Student registered successfully!')
        return redirect(url_for('dashboard'))
    return render_template('register_student.html')

@app.route('/users', methods=['GET', 'POST'])
def users():
    query = request.form.get('query') if request.method == 'POST' else ''
    if query:
        user_list = list(users_collection.find({"name": {"$regex": query, "$options": "i"}}))
    else:
        user_list = list(users_collection.find())
    return render_template('users.html', users=user_list, search=query)

@app.route('/edit_user/<user_id>', methods=['GET', 'POST'])
def edit_user(user_id):
    user = users_collection.find_one({'_id': ObjectId(user_id)})
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        users_collection.update_one({'_id': ObjectId(user_id)}, {'$set': {'name': name, 'email': email}})
        flash("User updated successfully.")
        return redirect(url_for('users'))
    return render_template('edit_user.html', user=user)

@app.route('/delete_user/<user_id>')
def delete_user(user_id):
    users_collection.delete_one({'_id': ObjectId(user_id)})
    flash("User deleted successfully.")
    return redirect(url_for('users'))

@app.route('/settings')
def settings():
    return render_template('settings.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))




camera = None  # global camera object

@app.route('/video_feed')
def video_feed():
    global camera
    if not camera:
        camera = VideoCamera()

    def gen(camera):
        while True:
            frame = camera.get_frame()
            if frame:
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')
            else:
                break

    return Response(gen(camera), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/capture', methods=['POST'])
def capture():
    global camera
    if not camera:
        camera = VideoCamera()
    try:
        path = camera.capture_image()
        flash(f"Image captured and saved to {path}")
    except Exception as e:
        flash(f"Capture failed: {e}")
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)

