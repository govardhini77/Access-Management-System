# Face Recognition System

A modern, beautiful, and functional face recognition system built with Flask and DeepFace. This system provides employee management, face enrollment, and real-time face recognition capabilities.

## Features

### 🎨 Modern UI/UX
- **Beautiful Design**: Modern gradient backgrounds with glassmorphism effects
- **Responsive Layout**: Works perfectly on desktop, tablet, and mobile devices
- **Interactive Elements**: Smooth animations and hover effects
- **Real-time Feedback**: Live status updates and notifications

### 👥 Employee Management
- **Add Employees**: Create new employee profiles with unique IDs
- **Employee Dashboard**: View all employees with enrollment status
- **Search & Filter**: Find employees quickly with real-time search
- **Delete Employees**: Remove employees and their face data

### 📸 Face Enrollment
- **Camera Integration**: Real-time camera feed for face capture
- **Quality Control**: Ensures only one face is detected
- **Visual Guide**: Circular guide overlay for optimal positioning
- **Instructions**: Clear guidelines for best enrollment results

### 🔍 Face Recognition
- **Real-time Recognition**: Live video feed with face detection
- **Access Control**: Grant/deny access based on recognized faces
- **Activity Log**: Track recognition events and access attempts
- **Statistics**: Monitor system usage and recognition rates

### 🛡️ Security Features
- **Biometric Authentication**: Secure face-based access control
- **Employee Database**: JSON-based employee management
- **Face Data Storage**: Secure storage of enrolled face images
- **Access Logging**: Complete audit trail of recognition events

## Installation

### Prerequisites
- Python 3.8 or higher
- Webcam for face enrollment and recognition
- Modern web browser with camera permissions

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd face-recognition-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the system**
   - Open your browser and go to `http://localhost:5001`
   - Allow camera permissions when prompted

## Usage Guide

### Getting Started

1. **Home Dashboard**
   - View system statistics and quick actions
   - Navigate to different sections of the system

2. **Add Employees**
   - Click "Add Employee" from the dashboard
   - Fill in employee details (name, email)
   - System generates unique employee ID automatically

3. **Face Enrollment**
   - Go to "Face Enrollment" page
   - Select an employee who needs enrollment
   - Follow on-screen instructions for face capture
   - Ensure good lighting and clear face visibility

4. **Face Recognition**
   - Navigate to "Face Recognition" page
   - Start the recognition system
   - View real-time recognition results
   - Monitor access logs and statistics

### Best Practices

#### For Face Enrollment:
- Ensure good lighting conditions
- Remove glasses, hats, or accessories
- Look directly at the camera
- Maintain a neutral expression
- Keep face centered in the circular guide

#### For Face Recognition:
- Ensure enrolled employees are present
- Check camera positioning and lighting
- Monitor recognition accuracy
- Review access logs regularly

## System Architecture

### Backend (Flask)
- **Employee Management**: JSON-based database
- **Face Processing**: DeepFace integration
- **API Endpoints**: RESTful API for frontend communication
- **Video Streaming**: Real-time camera feed processing

### Frontend (HTML/CSS/JavaScript)
- **Modern UI**: Glassmorphism design with gradients
- **Responsive Design**: Mobile-first approach
- **Real-time Updates**: Live status and feedback
- **Interactive Elements**: Smooth animations and transitions

### Face Recognition Engine
- **DeepFace**: Advanced face recognition models
- **FaceNet**: High-accuracy face embedding
- **OpenCV**: Real-time video processing
- **Quality Control**: Face detection and validation

## File Structure

```
face-recognition-system/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── employee_database.json # Employee data storage
├── dataset/              # Face enrollment images
├── static/               # Static assets (CSS, JS, images)
│   ├── barcodes/        # Generated barcodes
│   └── qrcodes/         # Generated QR codes
└── templates/           # HTML templates
    ├── dashboard.html    # Main dashboard
    ├── admin_dashboard.html # Employee management
    ├── capture.html      # Face enrollment
    ├── recognize.html    # Face recognition
    ├── add_employee.html # Add employee form
    └── enroll.html       # Enrollment management
```

## API Endpoints

### Employee Management
- `GET /` - Main dashboard
- `GET /dashboard` - Admin dashboard
- `GET /add_employee` - Add employee form
- `POST /add_employee` - Create new employee
- `POST /delete_employee/<id>` - Delete employee

### Face Enrollment
- `GET /enroll` - Enrollment management page
- `GET /capture/<id>` - Face capture for employee
- `POST /enroll_face` - Process face enrollment

### Face Recognition
- `GET /recognize` - Recognition interface
- `GET /recognize_feed` - Real-time video feed

### API
- `GET /api/employees` - Get all employees (JSON)

## Configuration

### Environment Variables
- `FLASK_ENV`: Set to 'development' for debug mode
- `PORT`: Server port (default: 5001)

### Database
- Employee data is stored in `employee_database.json`
- Face images are stored in `dataset/` directory
- DeepFace representations are cached automatically

## Troubleshooting

### Common Issues

1. **Camera not working**
   - Check browser permissions
   - Ensure no other applications are using the camera
   - Try refreshing the page

2. **Face enrollment fails**
   - Ensure good lighting
   - Check that only one face is visible
   - Remove glasses or accessories
   - Try different camera angles

3. **Recognition not working**
   - Verify employees are enrolled
   - Check camera positioning
   - Ensure adequate lighting
   - Review enrollment quality

4. **Performance issues**
   - Close other applications
   - Check system resources
   - Reduce video quality if needed

### Browser Compatibility
- Chrome (recommended)
- Firefox
- Safari
- Edge

## Security Considerations

- **Data Privacy**: Face images are stored locally
- **Access Control**: Implement additional authentication if needed
- **Audit Trail**: All recognition events are logged
- **Data Backup**: Regularly backup employee database

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions:
- Check the troubleshooting section
- Review the documentation
- Open an issue on GitHub

---

**Built with ❤️ using Flask, DeepFace, and modern web technologies**



