**Hand Gesture Volume Control**

   This project allows you to control your computer's system volume using hand gestures captured through a webcam. The application detects the distance between your thumb and index finger and adjusts the volume level accordingly.

   It uses OpenCV for video processing, MediaPipe for hand tracking, and PyCaw to interact with the Windows audio system.

**How It Works**

1. The webcam captures real-time video frames.

2. MediaPipe detects the hand and identifies 21 hand landmarks.

3. The positions of the thumb tip and index finger tip are extracted.

4. The distance between these two points is calculated.

5. This distance is mapped to the system volume range.

6. Moving your fingers closer decreases the volume, and moving them apart increases it.

7. A visual volume bar is also displayed on the screen to indicate the current volume level.

**Technologies Used**

Python

OpenCV

MediaPipe

NumPy

PyCaw (Windows Audio Control)    

