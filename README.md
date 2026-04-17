🔐 Intelligent Office Access Management System

A secure and efficient keyless entry system for modern workplaces, built using Flask and computer vision. This project replaces traditional access methods like keys and ID cards with face recognition, offering a more reliable and automated approach to managing office entry.

✨ Features

Face Recognition – Authenticates users using real-time facial detection

Keyless Entry – Removes dependency on physical keys or RFID cards

Flask Web App – Provides an interface for managing users and access

Secure & Scalable – Supports multiple users with maintained access logs

Real-Time Verification – Ensures fast and accurate identity validation

🛠️ Tech Stack

Frontend: HTML, CSS, JavaScript (Flask Templates)

Backend: Python (Flask Framework)

Computer Vision: OpenCV, DeepFace

Database: SQLite / MySQL

🚀 Getting Started

Clone the Repository

git clone https://github.com/govardhini77/Access-Management-System.git

cd Access-Management-System


Create a Virtual Environment

python -m venv venv

source venv/bin/activate   # Linux/Mac

venv\Scripts\activate      # Windows


Install Dependencies

pip install -r requirements.txt


Run the Application

python app.py

Open in browser: http://127.0.0.1:5000/


📸 How It Works

Admin registers users along with their facial data

When a user attempts entry, the system captures their face

The captured image is processed and compared with stored data

If recognized → Access Granted

If not recognized → Access Denied

📂 Project Structure

Access-Management-System/

│-- app.py

│-- templates/

│-- static/

│-- database/

│-- models/

│-- requirements.txt

│-- README.md

🎯 Use Cases

Corporate offices – Secure employee access

Universities – Controlled entry for staff and students

Smart homes – Personalized and keyless access

📌 Future Enhancements

Two-Factor Authentication (Face + OTP)

Cloud-based storage for better scalability

Mobile app integration

Analytics dashboard for tracking user activity

🤝 Contributing

Contributions are welcome. For major changes, please open an issue to discuss them.
