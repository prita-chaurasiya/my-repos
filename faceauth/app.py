from flask import Flask, render_template, request, redirect, url_for, flash
import cv2
import face_recognition
import numpy as np
import os
import pickle

app = Flask(__name__)
app.secret_key = 'your_secret_key'

ENCODING_DIR = 'encodings'
if not os.path.exists(ENCODING_DIR):
    os.makedirs(ENCODING_DIR)

def capture_face():
    cap = cv2.VideoCapture(0)
    ret = False
    frame = None
    for _ in range(30):  # Give time for webcam to adjust
        ret, frame = cap.read()
    cap.release()
    return frame if ret else None

def save_encoding(name, frame):
    face_locations = face_recognition.face_locations(frame)
    if not face_locations:
        return False, "No face detected"
    
    face_encoding = face_recognition.face_encodings(frame, face_locations)[0]
    with open(os.path.join(ENCODING_DIR, f"{name}.pkl"), 'wb') as f:
        pickle.dump(face_encoding, f)
    return True, "Face encoding saved"

def verify_face(frame):
    face_locations = face_recognition.face_locations(frame)
    if not face_locations:
        return False, "No face detected"
    
    input_encoding = face_recognition.face_encodings(frame, face_locations)[0]
    
    for filename in os.listdir(ENCODING_DIR):
        with open(os.path.join(ENCODING_DIR, filename), 'rb') as f:
            known_encoding = pickle.load(f)
            match = face_recognition.compare_faces([known_encoding], input_encoding)[0]
            if match:
                return True, filename.replace('.pkl', '')
    
    return False, "No matching face found"

@app.route('/')
def index():
    return redirect(url_for('register'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        frame = capture_face()
        if frame is not None:
            success, msg = save_encoding(username, frame)
            if success:
                flash('Registration successful!', 'success')
                return redirect(url_for('login'))
            else:
                flash(msg, 'danger')
        else:
            flash("Camera not accessible", 'danger')
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        frame = capture_face()
        if frame is not None:
            success, result = verify_face(frame)
            if success:
                flash(f'Welcome, {result}!', 'success')
            else:
                flash(result, 'danger')
        else:
            flash("Camera not accessible", 'danger')
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)
