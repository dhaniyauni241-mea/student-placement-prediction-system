import streamlit as st
import joblib
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Student Placement Prediction",
    page_icon="🎓",
    layout="wide"
)

# Load Model
model = joblib.load("placement_model.joblib")

# Header
st.markdown("""
# 🎓 Student Placement Prediction System
### Predict whether a student is likely to get placed
""")

st.divider()

# Create Two Columns
col1, col2 = st.columns(2)

with col1:
    cgpa = st.slider("📚 CGPA", 0.0, 10.0, 7.0)

    aptitude = st.slider(
        "🧠 Aptitude Score",
        0,
        100,
        70
    )

    communication = st.slider(
        "💬 Communication Score",
        0,
        100,
        70
    )

with col2:
    internships = st.slider(
        "💼 Number of Internships",
        0,
        10,
        1
    )

    technical = st.slider(
        "💻 Technical Skills Score",
        0,
        100,
        70
    )

st.divider()

if st.button("🚀 Predict Placement"):

    input_data = pd.DataFrame([{
        "CGPA": cgpa,
        "Aptitude": aptitude,
        "Communication": communication,
        "Internships": internships,
        "Technical_Skills": technical
    }])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("🎉 Congratulations! Student is likely to be PLACED.")

        st.balloons()

    else:
        st.error("⚠️ Student is likely NOT to be placed.")

        st.info(
            "Improve technical skills, aptitude, communication, and gain internship experience."
        )

st.divider()

st.markdown("""
### 📌 Input Features

- CGPA
- Aptitude Score
- Communication Score
- Number of Internships
- Technical Skills Score

### 🎯 Output

- Placed
- Not Placed

### 🛠 Technologies Used

- Python
- Pandas
- Scikit-Learn
- Streamlit
- Joblib
""")