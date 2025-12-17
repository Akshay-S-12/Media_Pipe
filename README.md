# MediaPipe 

This repository contains **basic MediaPipe projects** focused on **hand landmark detection** and a **finger counting system (1 to 5)**. The finger count is converted into **speech output** using Text-to-Speech..

---

## 📌 Project Overview

The main project detects a **single hand** using MediaPipe, counts the number of fingers shown (from **One to Five**), displays the count on the screen, and **speaks the count aloud** using a Text-to-Speech engine.


---

## ✋ Supported Outputs

The system detects and speaks only the following finger counts:

* One
* Two
* Three
* Four
* Five

---

## 📂 Repository Structure

```
Media_Pipe/
│
├── finger_count.py        # Finger counting using MediaPipe hand landmarks
├── hand.ipynb             # Hand landmark detection demo
├── face_landmark.ipynb    # Face landmark detection
├── face_mesh.ipynb        # Face mesh demo
├── pose_landmark.ipynb    # Pose landmark detection
└── README.md
```

---

## 🛠️ Technologies Used

* Python 3.x
* MediaPipe
* OpenCV
* pyttsx3 (Text-to-Speech)

---

## 📦 Installation

Install the required libraries using pip:

```
pip install opencv-python mediapipe pyttsx3
```

---

## ▶️ How to Run the Finger Count Project

```
python finger_count.py
```

### Instructions

* Show your hand in front of the webcam
* Raise fingers from **1 to 5**
* The detected number will be **displayed and spoken**
* Press **`q`** to exit

---


---

## 🎯 Applications

* Beginner computer vision project
* Assistive learning tool
* Human–computer interaction demo
* MediaPipe practice project

---


