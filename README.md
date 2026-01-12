Automated Attendance System

This project marks attendance using face recognition in real-time. It uses OpenCV and LBPH (Local Binary Patterns Histograms) for face recognition.

Note: The images used in this project are my personal images. Users need to add their own images in the dataset folder before running the code.

Features:

1)Marks attendance based on face recognition.

2)Works in real-time using a webcam.

3)Scalable to multiple users by adding more images to the dataset.

Project Structure:


Attendance_System

!attendance_system.py       
!trainer.yml                        
!README.md                  


Important: You must add your own images in the dataset/ folder before running the code. The system trains on these images to recognize faces.

How to Run:

1)Install dependencies:
pip install opencv-python numpy


2)Add images in the dataset/ folder.
Each image should clearly show the face you want to recognize.

3)Run the attendance system:
python attendance_system.py


The system will:

1)Detect your face via webcam.

2)Mark your attendance automatically in the output file or console.

Future Enhancements:

1)Support multiple users for real-time multi-person attendance.

2)Integrate with Excel or database to store attendance records automatically.

3)Improve recognition accuracy using more images per user.

Dependencies

1)OpenCV (opencv-python)

2)NumPy (numpy)
