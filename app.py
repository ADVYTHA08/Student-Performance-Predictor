
import streamlit as st
import pandas as pd
import joblib

# Load the saved machine learning model
model = joblib.load("student_performance_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)

# Application heading
st.title("🎓 Student Performance Predictor")

st.write(
    "Enter your academic details below "
    "to predict your expected examination score."
)

st.divider()

# Input section
st.subheader("Student Information")

study_hours = st.slider(
    "Daily Study Hours",
    min_value=1.0,
    max_value=10.0,
    value=5.0,
    step=0.5
)

attendance = st.slider(
    "Attendance Percentage",
    min_value=50,
    max_value=100,
    value=85
)

previous_score = st.slider(
    "Previous Exam Score",
    min_value=0,
    max_value=100,
    value=70
)

sleep_hours = st.slider(
    "Daily Sleep Hours",
    min_value=4.0,
    max_value=9.0,
    value=7.0,
    step=0.5
)

practice_tests = st.slider(
    "Practice Tests Completed",
    min_value=0,
    max_value=10,
    value=4
)

st.divider()

# Prediction button
if st.button("Predict Exam Score", type="primary"):

    # Prepare input in the same format as training data
    input_data = pd.DataFrame({
        "Study_Hours": [study_hours],
        "Attendance": [attendance],
        "Previous_Score": [previous_score],
        "Sleep_Hours": [sleep_hours],
        "Practice_Tests": [practice_tests]
    })

    # Generate prediction
    prediction = model.predict(input_data)[0]

    # Keep score within 0 to 100
    prediction = max(0, min(100, prediction))

    # Display result
    st.subheader("Prediction Result")

    st.metric(
        label="Predicted Final Score",
        value=f"{prediction:.2f} / 100"
    )

    st.progress(int(round(prediction)))

    st.success("Prediction generated successfully!")

    st.caption(
        "This is an educational demonstration using "
        "synthetic data. It is not a validated real-world "
        "student assessment tool."
    )

st.divider()

st.caption("Student Performance Predictor | Machine Learning Project")
