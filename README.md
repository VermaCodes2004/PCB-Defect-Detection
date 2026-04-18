# PCB Defect Detection and Severity Analysis

## 1. Introduction

This project focuses on the detection of defects in Printed Circuit Boards (PCB) using deep learning techniques. It aims to automate the inspection process in manufacturing by identifying defective regions and analyzing their severity levels. This helps improve quality control and reduces manual inspection effort.

---

## 2. Objective

* To detect defects in PCB images using a trained deep learning model
* To classify and analyze the severity of detected defects
* To build an efficient and automated inspection system

---

## 3. Technologies Used

* **Programming Language:** Python
* **Framework :** Ultralytics , OpenCV , Matplotlib
* **Backend:** Flask
* **Model:** YOLO (You Only Look Once)
* **Frontend:** HTML, CSS, JavaScript
* **Tools:** VS Code, Git, GitHub

---

## 4. Project Structure

* **app.py**
  Flask-based web application used to handle user requests and display results.

* **main.py**
  Main execution script responsible for running the defect detection model.

* **data.yaml**
  Contains dataset configuration including class labels and paths.

* **best.pt**
  Final trained YOLO model used for PCB defect detection.

* **best_epoch70.pt**
  Model checkpoint saved after 70 training epochs.

* **best_epoch100.pt**
  Model checkpoint saved after 100 training epochs.

* **static/**
  Contains static resources such as CSS, JavaScript, and images for the frontend.

* **templates/**
  Includes HTML files used for rendering the web interface.

## 5. Methodology

1. Data Collection: PCB images containing defects
2. Data Preprocessing: Image resizing and annotation
3. Model Training: YOLO model trained on PCB dataset
4. Detection: Model predicts defect regions in new images
5. Severity Analysis: Classifies defects based on intensity/impact

---

## 6. How to Run the Project

### Step 1: Clone Repository

git clone https://github.com/krunalpatil2208/PCB-DEFECT-DETECTION-AND-SEVERITY-ANALYSIS.git

### Step 2: Navigate to Project Folder

cd PCB-DEFECT-DETECTION-AND-SEVERITY-ANALYSIS

### Step 3: Install Dependencies

pip install -r requirements.txt

### Step 4: Run Application

python main.py

---

## 7. Output

* Detects defects in PCB images
* Highlights defective regions
* Provides severity classification

---

## 8. Applications

* PCB Manufacturing Industry
* Automated Quality Inspection
* Electronics Production Systems

---

## 9. Future Scope

* Real-time defect detection using live camera
* Deployment as a web application
* Improved accuracy using advanced models

---

## 10. Author

* Chandraprakash H. Verma
* GitHub: https://github.com/VermaCodes2004

---
