🔐 Intelligent Office Access Management System

A secure, keyless entry solution for modern offices — powered by Computer Vision and built with Flask. This system replaces traditional keys and access cards with face recognition technology, ensuring convenient, reliable, and secure office entry management.

✨ Features

✅ Face Recognition – Uses computer vision to authenticate users.
✅ Keyless Entry – Eliminates the need for physical keys or RFID cards.
✅ Flask Web App – User-friendly dashboard for managing access.
✅ Secure & Scalable – Logs and manages multiple users efficiently.
✅ Real-Time Verification – Quick and accurate identity confirmation.

🛠️ Tech Stack

Frontend: HTML, CSS, JavaScript (Flask Templates)

Backend: Python (Flask Framework)

Computer Vision: OpenCV, DeepFace

Database: SQLite / MySQL (for storing user credentials & logs)

🚀 Getting Started

Clone the Repository

git clone https://github.com/afridsk0069/Access-Management-System.git
cd Access-Management-System


Create a Virtual Environment

python -m venv venv
source venv/bin/activate   # for Linux/Mac
venv\Scripts\activate      # for Windows


Install Dependencies

pip install -r requirements.txt


Run the Application

python app.py


Open in browser: 👉 http://127.0.0.1:5000/

📸 How It Works

Admin registers employees with their face data.

Employees attempt to access the office entrance.

Camera captures the face → System authenticates using computer vision.

If recognized → Access Granted ✅

If not recognized → Access Denied ❌

📂 Project Structure
Access-Management-System/
│-- app.py                # Main Flask app
│-- templates/            # HTML templates
│-- static/               # CSS, JS, and assets
│-- database/             # User and access logs
│-- models/               # Trained face recognition models
│-- requirements.txt      # Dependencies
│-- README.md             # Project documentation

🎯 Use Cases

🏢 Corporate Offices – Secure entry for employees

🏫 Universities – Access control for staff and students

🏠 Smart Homes – Personalized, keyless access system

📌 Future Enhancements

🔐 Two-Factor Authentication (Face + OTP)

☁️ Cloud Storage for logs and user management

📱 Mobile App integration

📊 Analytics Dashboard for entry history

🤝 Contributing

Pull requests are welcome! If you’d like to suggest major changes, please open an issue first to discuss what you’d like to add.
