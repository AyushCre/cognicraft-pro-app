# 🤖 CogniCraft Pro: The Auto Project Generator

CogniCraft Pro is a smart web application that automatically generates end-to-end Machine Learning and utility projects from datasets (CSV, Excel, JSON) or from text extracted from images.

## ✨ Features

- **Multi-Format Dataset Support:** Load data from CSV, Excel, and JSON files.
- **Automatic Data Analysis:** View a quick Exploratory Data Analysis (EDA) report of the uploaded data.
- **Tabular Project Generation:**
  - Regression (Predict a Number)
  - Classification (Predict a Category)
- **Image-to-App Generation (Smart Assistant):**
  - Reads text from an image using OCR.
  - Understands the intent of the text (based on keywords) to suggest relevant projects.
  - Currently, it can generate utility apps like a **BMI Calculator** and a **Password Strength Checker**.

## 🛠️ Tech Stack

- **Language:** Python
- **Frontend:** Streamlit
- **Data Handling:** Pandas
- **Machine Learning:** Scikit-learn
- **Image Recognition (OCR):** Pytesseract & Pillow

## 🚀 Getting Started

To get a local copy up and running, follow these simple steps.

### Prerequisites

1.  **Python** (Version 3.8+ recommended)
2.  **Git**
3.  **Tesseract OCR Engine:** This is a required dependency for Pytesseract. Install it for your specific operating system.

### Installation & Running

1.  Clone the repository to your local machine:
    ```bash
    git clone [https://github.com/AyushCre/cognicraft-pro-app.git](https://github.com/AyushCre/cognicraft-pro-app.git)
    ```
2.  Navigate to the project directory:
    ```bash
    cd cognicraft-pro-app
    ```
3.  Install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```
4.  Run the Streamlit app:
    ```bash
    streamlit run app.py
    ```
The app will open in your browser at `http://localhost:8501`.