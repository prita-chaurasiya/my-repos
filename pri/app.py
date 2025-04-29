from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

# MongoDB setup
client = MongoClient('mongodb://localhost:27017/')
db = client['onboarding_db']
users = db['users']

# File upload setup
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        password = request.form['password']
        file = request.files['face_photo']

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            # Save data in MongoDB
            user_data = {
                "name": name,
                "email": email,
                "phone": phone,
                "password": password,
                "photo_path": filepath
            }
            users.insert_one(user_data)
            return render_template('success.html', name=name)
        else:
            return "Invalid file format. Only jpg, jpeg, png allowed."
    
    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)
