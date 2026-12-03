# Student Performance Predictor 📊

A Machine Learning web application that predicts student examination scores using academic and lifestyle-related features. Built using Python, Scikit-learn, and Streamlit.

## 🚀 Live Application

[Try Student Performance Predictor](https://student-performance-predictor-advytha.streamlit.app/)

## 📌 Project Overview

Student Performance Predictor uses a Linear Regression model to estimate a student's final examination score based on five input parameters.

The project demonstrates the complete Machine Learning workflow, from dataset creation and exploratory data analysis to model training, evaluation, and deployment.

## 🎯 Objectives

- Understand the end-to-end Machine Learning workflow.
- Perform data analysis and visualization.
- Train a Linear Regression model.
- Predict examination scores using student-related features.
- Deploy an interactive ML application.

## 📥 Input Features

| Feature | Description |
|---|---|
| Study Hours | Daily study duration |
| Attendance | Attendance percentage |
| Previous Score | Previous examination score |
| Sleep Hours | Daily sleep duration |
| Practice Tests | Number of practice tests completed |

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Google Colab
- GitHub

## 🤖 Machine Learning Approach

**Algorithm:** Linear Regression

Workflow:

1. Dataset creation
2. Data preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature selection
5. Train-test splitting
6. Model training
7. Model evaluation
8. Prediction
9. Model serialization using Joblib
10. Streamlit deployment

## 📂 Project Structure

```text
Student-Performance-Predictor/
│
├── app.py
├── Student_performance_predictor.ipynb
├── student_performance.csv
├── student_performance_model.pkl
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Execution

Clone the repository:

```bash
git clone https://github.com/ADVYTHA08/Student-Performance-Predictor.git
```

Navigate to the project directory:

```bash
cd Student-Performance-Predictor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 📈 Model Evaluation

The model was evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

## 📊 Dataset Information

This project uses a synthetically generated dataset created for educational and experimental purposes.

The dataset does not represent actual student records. Therefore, predictions and evaluation results should not be interpreted as evidence of real-world student performance.

## 🌐 Deployment

The application is deployed using Streamlit Community Cloud.

**Live Demo:** https://student-performance-predictor-advytha1.streamlit.app/

## 🔮 Future Improvements

- Experiment with additional regression algorithms.
- Evaluate using real-world, ethically sourced datasets.
- Improve model generalization.
- Add more interactive visualizations.
- Compare multiple ML models.

## 👩‍💻 Author

Created as an individual Machine Learning project to gain practical experience in data analysis, model development, and deployment.
