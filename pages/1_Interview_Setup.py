
import streamlit as st

st.set_page_config(
    page_title="Interview Setup",
    layout="wide"
)

st.title("Interview Setup")
st.write("Configure your mock interview before starting.")

st.divider()

# Candidate details
st.subheader("1. Candidate Information")

name = st.text_input("Full Name", placeholder="Enter your name")
email = st.text_input("Email Address", placeholder="Enter your email")

st.divider()

# Interview details
st.subheader("2. Interview Configuration")

col1, col2 = st.columns(2)

with col1:
    job_role = st.selectbox(
        "Select Job Role",
        [
            "Software Developer",
            "Python Developer",
            "Java Developer",
            "Data Analyst",
            "Machine Learning Engineer",
            "IoT Engineer",
            "Web Developer",
            "Network Engineer"
        ]
    )

    company = st.selectbox(
        "Select Company",
        [
            "General Placement",
            "TCS",
            "Infosys",
            "Wipro",
            "Accenture",
            "Capgemini",
            "Amazon",
            "Google"
        ]
    )

with col2:
    interview_type = st.selectbox(
        "Interview Category",
        [
            "HR Interview",
            "Technical Interview",
            "Coding Interview",
            "Project-Based Interview",
            "Full Placement Interview"
        ]
    )

    difficulty = st.selectbox(
        "Difficulty Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

duration = st.select_slider(
    "Interview Duration (Minutes)",
    options=[10, 15, 20, 30, 45],
    value=15
)

language = st.selectbox(
    "Interview Language",
    ["English", "Hindi"]
)

st.divider()

# Start configuration
st.subheader("3. Confirm Your Interview")

if st.button("Save Interview Configuration", type="primary",
             use_container_width=True):

    if not name.strip() or not email.strip():
        st.error("Please enter your name and email address.")

    elif "@" not in email or "." not in email:
        st.error("Please enter a valid email address.")

    else:
        st.session_state.interview_config = {
            "name": name.strip(),
            "email": email.strip(),
            "job_role": job_role,
            "company": company,
            "interview_type": interview_type,
            "difficulty": difficulty,
            "duration": duration,
            "language": language
        }

        st.session_state.interview_started = False

        st.success("Interview configuration saved successfully!")

        st.write("### Your Interview Summary")

        st.write(f"**Candidate:** {name}")
        st.write(f"**Job Role:** {job_role}")
        st.write(f"**Company:** {company}")
        st.write(f"**Interview Type:** {interview_type}")
        st.write(f"**Difficulty:** {difficulty}")
        st.write(f"**Duration:** {duration} minutes")
        st.write(f"**Language:** {language}")

        st.page_link(
            "pages/2_Interview_Room.py",
            label="Proceed to Interview Room"
        )

st.divider()

st.page_link("app.py", label="Back to Dashboard")
