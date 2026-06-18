# Phishing Email Detection Using Machine Learning

## Overview

This project is a simple phishing email detection system that classifies emails as **Phishing** or **Safe**. It analyzes the content of email messages and identifies suspicious patterns to help users detect potentially harmful emails.

## Features

* Detects phishing emails based on email content
* Classifies emails as Phishing or Safe
* Trained using machine learning techniques
* Simple and easy-to-use prediction system

## Technologies Used

* Python
* Pandas
* Scikit-learn
* TF-IDF Vectorizer
* Random Forest Classifier
* Joblib

## Project Files

* `emails.csv` – Dataset containing phishing and safe emails
* `train.py` – Model training script
* `predict.py` – Email prediction script
* `phishing_model.pkl` – Saved trained model
* `vectorizer.pkl` – Saved text vectorizer

## How to Run

1. Install dependencies:

   ```bash
   pip install pandas scikit-learn joblib
   ```

2. Train the model:

   ```bash
   python train.py
   ```

3. Run prediction:

   ```bash
   python predict.py
   ```

4. Enter an email message and view the prediction result.

## Expected Output

* ⚠ PHISHING EMAIL
* ✓ SAFE EMAIL

## Author

Cybersecurity Internship Project by SANJAY J


Train model screenshot : 

<img width="1509" height="918" alt="Screenshot 2026-06-18 at 2 25 07 PM" src="https://github.com/user-attachments/assets/ce9d8192-25fd-46c9-9c53-aa2212104d93" />

Phishing email screenshot : 

<img width="1512" height="915" alt="Screenshot 2026-06-18 at 2 25 34 PM" src="https://github.com/user-attachments/assets/f8c52a77-cf4d-4c5e-b01f-afd30d3551ed" />

Safe email screenshot : 

<img width="1509" height="916" alt="Screenshot 2026-06-18 at 2 26 15 PM" src="https://github.com/user-attachments/assets/798ba29e-a9d0-47b9-9d1b-7731b7562684" />





