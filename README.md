# Campus Surveillance System

A real-time face recognition system designed for campus surveillance and student tracking. This system uses computer vision and machine learning to identify and track students, faculty, and staff in a campus environment.

## 🎯 Features

- **Real-time Face Recognition**: Identifies known individuals using camera feed
- **Student Tracking**: Tracks entry and exit times of students
- **Database Integration**: Stores and manages student information and attendance records
- **Multi-threaded Processing**: Efficient handling of face detection and database operations
- **Automatic Cleanup**: Removes old tracking entries automatically

## 🛠️ Technologies Used

- **Python 3.x**: Core programming language
- **OpenCV**: Computer vision and image processing
- **face_recognition**: Face detection and recognition library
- **SQLite/Database**: Data storage for student records
- **Threading**: Concurrent processing for better performance

## 📁 Project Structure

```
Campus-Surveillance/
├── main_video.py           # Main application entry point
├── recognition.py          # Core face recognition functionality
├── simple_facerec.py      # Simplified face recognition class
├── sqlconnectivity.py     # Database connection and operations
├── studentracking.py      # Student tracking and attendance management
├── images/                 # Training images for face recognition (not included in repo)
├── haar-cascade-files-master/  # Haar cascade XML files for face detection
├── Dummycode/             # Test and development code
└── requirements.txt       # Python dependencies
```

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Yashborse4/Campus-Surveillance.git
   cd Campus-Surveillance
   ```

2. **Install required dependencies**
   ```bash
   pip install opencv-python
   pip install face-recognition
   pip install numpy
   pip install sqlite3
   ```

3. **Set up the images folder** (not included in repository)
   ```
   Create an 'images' folder in the project root
   Add training images of people to be recognized
   Name files with the person's name (e.g., "John_Doe.jpg")
   ```

4. **Configure database**
   - Ensure your database is set up with the required tables
   - Update database connection settings in `sqlconnectivity.py` if needed

## 🎮 Usage

1. **Run the main surveillance system**
   ```bash
   python main_video.py
   ```

2. **Run standalone face recognition**
   ```bash
   python recognition.py
   ```

## 🔧 Configuration

- **Camera Settings**: Modify camera index in `main_video.py` (default: 0)
- **Recognition Threshold**: Adjust face matching threshold in recognition modules
- **Tracking Duration**: Configure how long entries remain active in the tracking system
- **Database Settings**: Update connection parameters in `sqlconnectivity.py`

## 📊 Key Components

### Face Recognition Engine
- Uses the `face_recognition` library for accurate face detection
- Implements confidence scoring for match quality
- Supports multiple face detection in single frame

### Student Tracking System
- Automatically logs entry/exit times
- Maintains active student dictionary
- Periodic cleanup of inactive entries

### Database Integration
- Stores student information (name, year, division, mobile)
- Tracks attendance with timestamps
- Provides query capabilities for student data

## 🔒 Privacy & Security

- **Data Protection**: Student images are not stored in the repository
- **Local Processing**: Face recognition happens locally, no external API calls
- **Secure Storage**: Database credentials and sensitive data should be properly secured

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📋 Requirements

- Python 3.7+
- Webcam or camera device
- Sufficient processing power for real-time video processing
- Training images for face recognition

## 🐛 Known Issues

- Performance may vary based on lighting conditions
- Requires clear, frontal face images for best accuracy
- Camera quality affects recognition performance

## 📞 Support

For support and questions, please open an issue on GitHub.

## 📄 License

This project is developed as part of a Final Year Project for educational purposes.

## 👥 Authors

- **Yash Borse** - *Initial work* - [Yashborse4](https://github.com/Yashborse4)

## 🙏 Acknowledgments

- Face recognition library developers
- OpenCV community
- Academic supervisors and project guides

---

**Note**: This system is designed for educational and research purposes. Ensure compliance with privacy laws and institutional policies when deploying in real environments.
