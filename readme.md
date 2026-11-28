# 📧 Email Spam Detection System

### NLP | Machine Learning | Logistic Regression | Streamlit

An NLP-based Email Spam Detection System that classifies email messages as **Spam** or **Not Spam** using Natural Language Processing and Machine Learning techniques.

The project uses the **Bag of Words (BoW)** approach through Scikit-learn's CountVectorizer to convert text into numerical features and **Logistic Regression** to perform binary classification.

---

## 📌 Project Overview

Email spam is one of the common problems in digital communication. Unwanted and suspicious emails can contain misleading information, fraudulent offers, and potentially harmful links.

This project aims to identify spam emails using Natural Language Processing (NLP) and Machine Learning.

Users can enter an email message into a simple Streamlit web application and receive an instant prediction.

## ✨ Key Features

- **Email Classification:** Classifies messages as Spam or Not Spam.
- **Natural Language Processing:** Processes textual email data for machine learning.
- **Bag of Words:** Converts email text into numerical features using CountVectorizer.
- **Logistic Regression:** Uses a supervised machine learning algorithm for classification.
- **Interactive Interface:** Provides a simple web interface built with Streamlit.
- **Pre-trained Model:** Loads the saved model and vectorizer for predictions.
- **Real-time Prediction:** Analyzes user-provided email messages.

## 🛠️ Technologies & Libraries

| Technology          | Purpose                                 |
| ------------------- | --------------------------------------- |
| Python              | Programming language                    |
| Pandas              | Data cleaning and manipulation          |
| NumPy               | Numerical operations                    |
| Scikit-learn        | Machine Learning and text vectorization |
| CountVectorizer     | Bag of Words text representation        |
| Logistic Regression | Email classification                    |
| Joblib              | Saving and loading trained objects      |
| Streamlit           | Web application frontend                |
| Jupyter Notebook    | Data analysis and model development     |

## 🧠 Machine Learning Workflow

1. **Dataset Loading:** Loaded the email dataset using Pandas.
2. **Data Cleaning:** Cleaned and prepared the dataset for model training.
3. **Text Vectorization:** Applied CountVectorizer using the Bag of Words technique.
4. **Data Splitting:** Split the dataset into training and testing sets.
5. **Model Training:** Trained a Logistic Regression classification model.
6. **Model Evaluation:** Evaluated the trained model using classification metrics.
7. **Model Saving:** Saved the trained model and CountVectorizer using Joblib.
8. **Deployment:** Integrated the saved objects into a Streamlit application.

## 📂 Project Structure

```text
email_spam_detection/
│
├── datacleaning/
│   ├── Email_spam.csv
│   └── FINAL_EMAIL_SPAM.ipynb
│
├── frontend/
│   ├── app.py
│   ├── model.pkl
│   └── cv.pkl
│
├── README.md
└── requirements.txt
```

## ⚙️ Installation & Setup

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/anshnegi2005/email-spam-detection.git
```

### 2. Navigate to the Project Directory

```bash
cd email-spam-detection
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
python -m streamlit run frontend/app.py
```

### 5. Open the Application

After executing the command, Streamlit will generate a local URL.

Open that URL in your browser to access the Email Spam Detection application.

## 🔍 How It Works

The application follows a simple NLP-based classification process:

```text
       User Email Input
              |
              v
      CountVectorizer
       (Bag of Words)
              |
              v
      Numerical Features
              |
              v
      Logistic Regression
              |
              v
       Model Prediction
              |
        +-----+-----+
        |           |
        v           v
      Spam       Not Spam
```

## 📊 Model Evaluation

The model can be evaluated using the following classification metrics:

- Accuracy Score
- Precision
- Recall
- F1 Score
- Confusion Matrix
- Classification Report

## 🎯 Project Objective

The objective of this project is to understand and implement Natural Language Processing and Machine Learning concepts to solve a real-world text classification problem.

It demonstrates the practical application of text vectorization, supervised learning, model evaluation, and deployment using Streamlit.

## 🚀 Future Improvements

- Improve text preprocessing techniques.
- Experiment with additional classification algorithms.
- Improve model performance using hyperparameter tuning.
- Add prediction confidence scores.
- Deploy the application online.

## 👨‍💻 Author

**Ansh Singh Negi**

BCA Graduate | Python | Machine Learning | NLP | Data Analysis

## 🔗 GitHub Repository

[Email Spam Detection - View Source Code](https://github.com/anshnegi2005/email-spam-detection)

---

