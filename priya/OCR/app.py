# from flask import Flask, flash, render_template, request, redirect, url_for, session, jsonify, Response
# from auth import auth
# from camera import VideoCamera, extract_aadhaar_data, extract_pan_data
# from models.database import init_db
# import pytesseract
# from pytesseract import pytesseract
# from PIL import Image
# import cv2
# from text_processing import extract_pan_data, extract_aadhar_data, profile_data
# from datetime import datetime


# app = Flask(__name__)
# app.secret_key = "super_secret_key"
# pytesseract.tesseract_cmd =  r'C:\Tesseract-OCR\tesseract.exe'
# # Initialize Database 
# init_db(app)

# # Register Blueprints
# app.register_blueprint(auth, url_prefix="/auth")

# video_camera = None
# is_capturing = False

# # Home Page
# @app.route("/")
# def index():
#     return render_template("index.html")

# # Dashboard for Logged-in Users
# @app.route("/dashboard")
# def dashboard():
#     if "username" in session:
#         return render_template("dashboard.html", username=session["username"])
#     return redirect(url_for("auth.login"))

# @app.route("/profile")
# def profile():
#     if "username" in session:
#         # Fetch extracted data from MongoDB
#         user_data = profile_data()
#         return render_template("profile.html", user_data=user_data)
    
    
#     return redirect(url_for("auth.login"))



# # Open Video Feed
# @app.route("/video_feed")
# def video_feed():
#     global video_camera
#     if video_camera is None:
#         video_camera = VideoCamera()  # Create an instance if not initialized

#     def generate_frames():
#         while True:
#             frame = video_camera.get_frame()
#             if frame:
#                 yield (b"--frame\r\n"
#                        b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n\r\n")
#             else:
#                 break

#     return Response(generate_frames(), mimetype="multipart/x-mixed-replace; boundary=frame")


# import os
# # Capture and Extract Aadhaar/PAN Data
# @app.route("/capture", methods=["POST"])
# def capture():
#     global video_camera
#     if "username" not in session:
#         return redirect(url_for("auth.login"))
#     if video_camera is None:
#         return "Error: video_camera is not initialized", 500
#     card_type = request.form.get("card_type")
#     # Get the absolute path to the static folder
#     BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#     filename = os.path.join(BASE_DIR, 'static', 'captured_images', 'pan-card.jpg')
#     image_path = video_camera.capture_image(filename)

#     # Extract text using Tesseract
#     config = r'--oem 1 --psm 6 -l eng'
#     # image = cv2.imread(image_path)
#     image = cv2.imread(filename)
#     gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
#     # denoised_img = cv2.medianBlur(gray_image, 3)
#     text = pytesseract.image_to_string(gray_image, config=config)
#     print(f"image read {image}")

#     print(text)
    
#     print(f"Card type : {card_type}")
#     # Identify Card Type and Extract Data
#     if card_type == "aadhaar":
#         data = extract_aadhar_data(text)
#     elif card_type == "pan":
#         data = extract_pan_data(text)
#     else:
#         data = {"Error": "Invalid card type"}

# from models.database import mongo 
# existing_student = mongo.db.student_details.find_one({
#         "$or": [
#             {"AD_No": identifier},
#             {"PAN_Number": identifier}
#         ]
#     })

# today = datetime.now().strftime("%Y-%m-%d")

#     if existing_student:
#         # Check if attendance already marked today
#         attendance_marked = mongo.db.attendance.find_one({
#             "identifier": identifier,
#             "date": today
#         })

#         if attendance_marked:
#             return jsonify({"status": "already_marked", "message": f"Attendance already marked for {name} today."})
        
#         mongo.db.attendance.insert_one({
#             "identifier": identifier,
#             "name": name,
#             "date": today,
#             "time": datetime.now().strftime("%H:%M:%S")
#         })

#         return jsonify({"status": "success", "message": f"Attendance marked successfully for {name}."})
    
#     else:
#         # New user - save and mark attendance
#         new_data = {
#             "Name": name,
#             "DOB": dob,
#         }
#         if card_type == "aadhaar":
#             new_data["Gender"] = gender
#             new_data["AD_No"] = ad_no
#         else:
#             new_data["PAN_Holder_Name"] = name
#             new_data["Father_Name"] = father_name
#             new_data["PAN_Number"] = pan_no

#         mongo.db.student_details.insert_one(new_data)

#         mongo.db.attendance.insert_one({
#             "identifier": identifier,
#             "name": name,
#             "date": today,
#             "time": datetime.now().strftime("%H:%M:%S")
#         })

#     return jsonify({"status": "success", "message": f"New student {name} added and attendance marked!"})  
       
   

    
  

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, flash, render_template, request, redirect, url_for, session, jsonify, Response
from auth import auth
from camera import VideoCamera, extract_aadhaar_data, extract_pan_data
from models.database import init_db, mongo
import pytesseract
from pytesseract import pytesseract
from PIL import Image
import cv2
from text_processing import extract_pan_data, extract_aadhar_data, profile_data
from datetime import datetime
import os
from models.database import init_db, mongo

app = Flask(__name__)
app.secret_key = "super_secret_key"
pytesseract.tesseract_cmd = r'C:\Tesseract-OCR\tesseract.exe'

# Initialize Database 
init_db(app)

# Register Blueprints
app.register_blueprint(auth, url_prefix="/auth")

video_camera = None
is_capturing = False

# Home Page
@app.route("/")
def index():
    return render_template("index.html")

# Dashboard for Logged-in Users
@app.route("/dashboard")
def dashboard():
    if "username" in session:
        return render_template("dashboard.html", username=session["username"])
    return redirect(url_for("auth.login"))

@app.route("/profile")
def profile():
    if "username" in session:
        user_data = profile_data()
        return render_template("profile.html", user_data=user_data)
    return redirect(url_for("auth.login"))

# Video Feed Route
@app.route("/video_feed")
def video_feed():
    global video_camera
    if video_camera is None:
        video_camera = VideoCamera()

    def generate_frames():
        while True:
            frame = video_camera.get_frame()
            if frame:
                yield (b"--frame\r\n"
                       b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n\r\n")
            else:
                break

    return Response(generate_frames(), mimetype="multipart/x-mixed-replace; boundary=frame")

# Capture and Process Aadhaar/PAN
@app.route("/capture", methods=["POST"])
def capture():
    global video_camera
    if "username" not in session:
        return redirect(url_for("auth.login"))
    
    if video_camera is None:
        return "Error: video_camera is not initialized", 500

    card_type = request.form.get("card_type")
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    filename = os.path.join(BASE_DIR, 'static', 'captured_images', 'card.jpg')
    image_path = video_camera.capture_image(filename)

    config = r'--oem 1 --psm 6 -l eng'
    image = cv2.imread(filename)
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray_image, config=config)

    # Extract Data Based on Card Type
    if card_type == "aadhaar":
        name, dob, gender, ad_no = extract_aadhar_data(text)
        identifier = ad_no
    elif card_type == "pan":
        pan_no, name, father_name, dob = extract_pan_data(text)
        identifier = pan_no
    else:
        return jsonify({"status": "error", "message": "Invalid card type"})

    today = datetime.now().strftime("%Y-%m-%d")

    # Check if student exists
    from models.database import mongo 
    existing_student = mongo.db.student_details.find_one({
        "$or": [
            {"AD_No": identifier},
            {"PAN_Number": identifier}
        ]
    })

    if existing_student:
        # Already exists, check attendance
        already_marked = mongo.db.attendance.find_one({
            "identifier": identifier,
            "date": today
        })
        if already_marked:
            return jsonify({"status": "already_marked", "message": f"Attendance already marked for {name} today."})

    
    if __name__ == "__main__":
      app.run(debug=True)
