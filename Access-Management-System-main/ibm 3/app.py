# -------------------------------
#        IMPORT LIBRARIES
# -------------------------------
import cv2
import os
import numpy as np
import pandas as pd
import uuid
import json
import random
import string
from flask import Flask, render_template, Response, request, redirect, url_for, flash, jsonify, session
import base64
from io import BytesIO
from deepface import DeepFace
import time
from datetime import datetime
from functools import wraps
import qrcode
from PIL import Image

# -------------------------------
#         FLASK APP INIT
# -------------------------------
app = Flask(__name__)
app.secret_key = 'a-very-secret-key-for-face-rec-app'  # Secure your sessions

# -------------------------------
#         CONFIGURATION
# -------------------------------
DATASET_PATH = 'dataset'  # Path to store face images
EMPLOYEE_DB_PATH = 'employee_database.json'  # Path to employee database
ADMIN_CREDENTIALS = {
    'admin': 'admin123'  # Replace with hashed credentials in production
}

# Ensure directories exist
os.makedirs(DATASET_PATH, exist_ok=True)
os.makedirs('static/barcodes', exist_ok=True)
os.makedirs('static/qrcodes', exist_ok=True)

MODEL_NAME = "Facenet"  # DeepFace model

# -------------------------------
#         LOAD MODEL
# -------------------------------
recognition_status = {}
try:
    DeepFace.build_model(MODEL_NAME)
    print(f"{MODEL_NAME} model loaded successfully.")
except Exception as e:
    print(f"Error loading DeepFace model: {e}")

# -------------------------------
#     ADMIN LOGIN DECORATOR
# -------------------------------
def admin_required(f):
    """Decorator to restrict access to admin users only."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_logged_in' not in session:
            flash("Please login as admin to access this feature.", "error")
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

# -------------------------------
#      DATABASE UTILITIES
# -------------------------------
def load_employee_db():
    """Load employee database from JSON file."""
    try:
        with open(EMPLOYEE_DB_PATH, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_employee_db(data):
    """Save updated employee data to JSON file."""
    with open(EMPLOYEE_DB_PATH, 'w') as f:
        json.dump(data, f, indent=4)

def get_employee_by_id(employee_id):
    """Retrieve employee data by ID."""
    db = load_employee_db()
    return db.get(employee_id)

def update_employee_face_status(employee_id, enrolled=True):
    """Update whether the employee has enrolled their face."""
    db = load_employee_db()
    if employee_id in db:
        db[employee_id]['face_enrolled'] = enrolled
        save_employee_db(db)

def generate_unique_id():
    """Generate a unique 5-digit alphanumeric employee ID."""
    while True:
        chars = string.ascii_uppercase + string.digits
        employee_id = ''.join(random.choice(chars) for _ in range(5))
        db = load_employee_db()
        if employee_id not in db:
            return employee_id

def generate_barcode(employee_id):
    """Generate and save a barcode image for the given employee ID."""
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(employee_id)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    barcode_path = f"static/barcodes/{employee_id}.png"
    img.save(barcode_path)
    return barcode_path

def check_duplicate_email(email):
    """Prevent duplicate email registration."""
    db = load_employee_db()
    return any(emp.get('email') == email for emp in db.values())

def check_duplicate_face_enrollment(employee_id):
    """Check if face is already enrolled."""
    db = load_employee_db()
    if employee_id in db:
        return db[employee_id].get('face_enrolled', False)
    return False

# -------------------------------
#     DATASET FILE HANDLERS
# -------------------------------
def get_user_enrollment_path(user_id):
    """Return path to the user's enrollment image file."""
    for filename in os.listdir(DATASET_PATH):
        if filename.startswith(f"{user_id}_"):
            return os.path.join(DATASET_PATH, filename)
    return None

def get_all_users():
    """Extract all user IDs and names from dataset filenames."""
    users = {}
    for filename in os.listdir(DATASET_PATH):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            try:
                user_id, user_name = filename.split('_', 1)
                user_name = os.path.splitext(user_name)[0]
                users[user_id] = user_name
            except ValueError:
                continue
    return users

# -------------------------------
#         AUTH ROUTES
# -------------------------------
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Render and handle admin login."""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username in ADMIN_CREDENTIALS and ADMIN_CREDENTIALS[username] == password:
            session['admin_logged_in'] = True
            session['admin_username'] = username
            flash("Admin login successful!", "success")
            return redirect(url_for('dashboard'))
        flash("Invalid username or password.", "error")
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    """Handle admin logout."""
    session.pop('admin_logged_in', None)
    session.pop('admin_username', None)
    flash("Admin logged out successfully.", "success")
    return redirect(url_for('index'))

# -------------------------------
#         UI ROUTES
# -------------------------------
@app.route('/')
def index():
    """Homepage route."""
    return render_template('dashboard.html')

@app.route('/dashboard')
@admin_required
def dashboard():
    """Admin dashboard showing employee list and status."""
    db = load_employee_db()
    employees = []
    for emp_id, emp_data in db.items():
        face_enrolled = get_user_enrollment_path(emp_id) is not None
        emp_data['face_enrolled'] = face_enrolled
        employees.append(emp_data)
    employees.sort(key=lambda x: x['name'])  # Sort by name
    return render_template('admin_dashboard.html', employees=employees)

@app.route('/enroll')
@admin_required
def enroll_page():
    """Render page listing employees without enrolled faces."""
    db = load_employee_db()
    employees = [emp for emp in db.values() if not emp.get('face_enrolled', False)]
    return render_template('enroll.html', employees=employees)

@app.route('/recognize')
def recognize_page():
    """Page to view face recognition camera feed."""
    db = load_employee_db()
    enrolled_employees = [emp for emp in db.values() if emp.get('face_enrolled', False)]
    return render_template('recognize.html', employees=enrolled_employees)

@app.route('/add_employee', methods=['GET', 'POST'])
@admin_required
def add_employee():
    """Form to add a new employee."""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        if not name or not email:
            flash("Name and email are required.", "error")
            return render_template('add_employee.html')
        if check_duplicate_email(email):
            flash("An employee with this email already exists.", "error")
            return render_template('add_employee.html')

        employee_id = generate_unique_id()
        barcode_path = generate_barcode(employee_id)
        
        db = load_employee_db()
        db[employee_id] = {
            "id": employee_id,
            "name": name,
            "email": email,
            "face_enrolled": False,
            "barcode_path": barcode_path,
            "created_at": datetime.now().isoformat()
        }
        save_employee_db(db)
        flash(f"Employee {name} added successfully with ID: {employee_id}", "success")
        return redirect(url_for('dashboard'))
    
    return render_template('add_employee.html')

@app.route('/capture/<employee_id>')
@admin_required
def capture_face(employee_id):
    """Capture employee's face for enrollment."""
    employee = get_employee_by_id(employee_id)
    if not employee:
        flash("Employee not found.", "error")
        return redirect(url_for('dashboard'))
    if check_duplicate_face_enrollment(employee_id):
        flash("This employee's face is already enrolled.", "error")
        return redirect(url_for('dashboard'))
    return render_template('capture.html', employee=employee)

# -------------------------------
#         ENROLLMENT API
# -------------------------------
@app.route('/enroll_face', methods=['POST'])
@admin_required
def enroll_face():
    """API endpoint to enroll a face."""
    data = request.get_json()
    employee_id = data['employee_id']
    image_data = data['image_data'].split(',')[1]
    
    try:
        if check_duplicate_face_enrollment(employee_id):
            return jsonify({"status": "error", "message": "Face is already enrolled for this employee."})

        frame = cv2.imdecode(np.frombuffer(base64.b64decode(image_data), dtype=np.uint8), cv2.IMREAD_COLOR)
        faces = DeepFace.extract_faces(img_path=frame, enforce_detection=True, detector_backend='opencv')

        if len(faces) != 1:
            return jsonify({"status": "error", "message": "Ensure one face is clearly visible."})

        employee = get_employee_by_id(employee_id)
        if not employee:
            return jsonify({"status": "error", "message": "Employee not found."})

        filename = f"{employee_id}_{employee['name']}.jpg"
        cv2.imwrite(os.path.join(DATASET_PATH, filename), frame)

        update_employee_face_status(employee_id, True)

        # Remove old model cache
        pkl_path = os.path.join(DATASET_PATH, f"representations_{MODEL_NAME.lower()}.pkl")
        if os.path.exists(pkl_path):
            os.remove(pkl_path)

        return jsonify({"status": "success", "message": "Face enrolled successfully!"})

    except ValueError:
        return jsonify({"status": "error", "message": "No face detected. Please try again."})
    except Exception as e:
        return jsonify({"status": "error", "message": f"Server error: {e}"})

# -------------------------------
#     FACE RECOGNITION FEED
# -------------------------------
@app.route('/recognize_feed')
def recognize_feed():
    """Live camera feed for face recognition."""
    def generate():
        cam = cv2.VideoCapture(0)
        font = cv2.FONT_HERSHEY_SIMPLEX

        while True:
            success, frame = cam.read()
            if not success:
                break
            frame = cv2.flip(frame, 1)

            try:
                dfs = DeepFace.find(img_path=frame, db_path=DATASET_PATH, model_name=MODEL_NAME, enforce_detection=False, silent=True)
                if dfs and not dfs[0].empty:
                    top_result = dfs[0].iloc[0]
                    identity_path = top_result['identity']
                    filename = os.path.basename(identity_path)
                    employee_id, employee_name = filename.split('_', 1)
                    employee_name = os.path.splitext(employee_name)[0]

                    employee = get_employee_by_id(employee_id)
                    x, y, w, h = top_result['source_x'], top_result['source_y'], top_result['source_w'], top_result['source_h']
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

                    cv2.putText(frame, f"Name: {employee_name}", (x, y - 30), font, 0.7, (0, 255, 0), 2)
                    cv2.putText(frame, f"ID: {employee_id}", (x, y - 10), font, 0.7, (0, 255, 0), 2)
                    cv2.putText(frame, "ACCESS GRANTED", (20, 50), font, 1, (0, 255, 0), 2)
                else:
                    cv2.putText(frame, "NO FACE DETECTED", (20, 50), font, 1, (0, 0, 255), 2)
            except Exception:
                cv2.putText(frame, "PROCESSING...", (20, 50), font, 1, (255, 255, 0), 2)

            ret, buffer = cv2.imencode('.jpg', frame)
            yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')

        cam.release()

    return Response(generate(), mimetype='multipart/x-mixed-replace; boundary=frame')

# -------------------------------
#         DELETE EMPLOYEE
# -------------------------------
@app.route('/delete_employee/<employee_id>', methods=['POST'])
@admin_required
def delete_employee(employee_id):
    """Remove an employee and their data."""
    db = load_employee_db()

    if employee_id in db:
        enrollment_path = get_user_enrollment_path(employee_id)
        if enrollment_path and os.path.exists(enrollment_path):
            os.remove(enrollment_path)

        barcode_path = db[employee_id].get('barcode_path')
        if barcode_path and os.path.exists(barcode_path):
            os.remove(barcode_path)

        del db[employee_id]
        save_employee_db(db)

        pkl_path = os.path.join(DATASET_PATH, f"representations_{MODEL_NAME.lower()}.pkl")
        if os.path.exists(pkl_path):
            os.remove(pkl_path)

        flash("Employee deleted successfully.", "success")
    else:
        flash("Employee not found.", "error")

    return redirect(url_for('dashboard'))

# -------------------------------
#         API: ALL EMPLOYEES
# -------------------------------
@app.route('/api/employees')
def api_employees():
    """API to get list of all employees and their face enrollment status."""
    db = load_employee_db()
    employees = []
    for emp_id, emp_data in db.items():
        face_enrolled = get_user_enrollment_path(emp_id) is not None
        emp_data['face_enrolled'] = face_enrolled
        employees.append(emp_data)
    return jsonify(employees)

# -------------------------------
#         RUN SERVER
# -------------------------------
if __name__ == '__main__':
    # Clean up any cached representation files before launching
    for file in os.listdir(DATASET_PATH):
        if file.endswith(".pkl"):
            os.remove(os.path.join(DATASET_PATH, file))
    app.run(host='0.0.0.0', port=5001, debug=True)
