
import streamlit as st

st.set_page_config(
    page_title="AI Interview Pro",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background-color: #111b2e;
}

h1, h2, h3 {
    color: #f8fafc;
}

p, label {
    color: #cbd5e1;
}

div.stButton > button {
    background: #2563eb;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 10px 18px;
    font-weight: 600;
}

div.stButton > button:hover {
    background: #1d4ed8;
    color: white;
}

.metric-card {
    background: #17243a;
    border: 1px solid #293c57;
    padding: 20px;
    border-radius: 12px;
    min-height: 115px;
}

.hero {
    background: linear-gradient(120deg, #172d50, #183c55);
    border: 1px solid #315477;
    padding: 30px;
    border-radius: 16px;
    margin-bottom: 20px;
}

.small-text {
    color: #94a3b8;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION INITIALIZATION ----------------

if "interview_config" not in st.session_state:
    st.session_state.interview_config = None

if "interview_started" not in st.session_state:
    st.session_state.interview_started = False


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("AI Interview Pro")
    st.caption("Your AI-powered placement coach")

    st.divider()

    st.markdown("### Navigation")

    st.page_link("app.py", label="Dashboard", icon="🏠")

    st.page_link(
        "pages/1_Interview_Setup.py",
        label="Interview Setup",
        icon="⚙️"
    )

    st.page_link(
        "pages/2_Interview_Room.py",
        label="Interview Room",
        icon="🎙️"
    )

    st.page_link(
        "pages/3_Performance_Report.py",
        label="Performance Report",
        icon="📊"
    )

    st.divider()

    st.caption("Version 1.0 | Phase 1")
    st.caption("Developed for placement preparation")


# ---------------- MAIN DASHBOARD ----------------

st.markdown("""
<div class="hero">
    <h1>Welcome to AI Interview Pro</h1>
    <h3>Practice smarter. Communicate better. Get placement ready.</h3>
    <p class="small-text">
        Prepare for HR, technical and coding interviews
        through an intelligent interview practice platform.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- METRICS ----------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <h3>0</h3>
        <p>Interviews Completed</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <h3>0/100</h3>
        <p>Average Interview Score</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <h3>0</h3>
        <p>Skills Practiced</p>
    </div>
    """, unsafe_allow_html=True)


st.write("")
st.subheader("Start your preparation")

left, right = st.columns(2)

with left:
    st.markdown("### 🎯 Mock Interview")
    st.write(
        "Practice with an AI interviewer and improve "
        "your technical and communication skills."
    )

    st.page_link(
        "pages/1_Interview_Setup.py",
        label="Configure Interview",
        icon="🚀",
        use_container_width=True
    )

with right:
    st.markdown("### 📈 Performance Analysis")
    st.write(
        "Review your interview results, identify weaknesses "
        "and improve your placement readiness."
    )

    st.page_link(
        "pages/3_Performance_Report.py",
        label="View Report",
        icon="📊",
        use_container_width=True
    )


st.divider()

st.subheader("Available Interview Categories")

a, b, c = st.columns(3)

with a:
    st.markdown("#### HR Interview")
    st.write("Communication, personality and behavioral questions.")

with b:
    st.markdown("#### Technical Interview")
    st.write("Programming, DBMS, OS, DSA and computer networks.")

with c:
    st.markdown("#### Coding Interview")
    st.write("Programming logic and problem-solving practice.")


st.divider()

st.info(
    "Phase 1 prototype: The dashboard is ready. "
    "AI interview functionality will be integrated in upcoming phases."
)

import streamlit as st

st.set_page_config(
    page_title="AI Interview Pro",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}
.main-title {
    font-size: 42px;
    font-weight: bold;
    color: #ffffff;
}
.subtitle {
    font-size: 17px;
    color: #aab6c8;
}
.dashboard-card {
    background-color: #1d293b;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #344258;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("AI Interview Pro")
st.sidebar.caption("Your personal interview preparation platform")

st.sidebar.page_link("app.py", label="Dashboard")
st.sidebar.page_link(
    "pages/1_Interview_Setup.py",
    label="Interview Setup"
)
st.sidebar.page_link(
    "pages/2_Interview_Room.py",
    label="Interview Room"
)
st.sidebar.page_link(
    "pages/3_Performance_Report.py",
    label="Performance Report"
)

# Dashboard heading
st.markdown(
    '<div class="main-title">AI Interview Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Practice smarter. Prepare better. '
    'Improve your interview skills.</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# Welcome section
st.subheader("Welcome to AI Interview Pro")

st.write(
    "Prepare for your placement interviews with a structured "
    "mock interview experience. Practice technical questions, "
    "HR questions and project-based interviews."
)

st.write("")

# Metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Interview Categories", "5")

with col2:
    st.metric("Difficulty Levels", "3")

with col3:
    st.metric("Practice Duration", "10-45 min")

st.write("")
st.divider()

# Main sections
st.subheader("Start Your Preparation")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Interview Setup")
    st.write(
        "Select your job role, company, interview type "
        "and difficulty level."
    )

    if st.button("Configure Interview", use_container_width=True):
        st.switch_page("pages/1_Interview_Setup.py")

with col2:
    st.markdown("### Performance Report")
    st.write(
        "Review your interview performance and identify "
        "areas for improvement."
    )

    if st.button("View Report", use_container_width=True):
        st.switch_page("pages/3_Performance_Report.py")

st.divider()

st.subheader("Available Interview Categories")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**HR Interview**")
    st.write("Communication and personality questions.")

with col2:
    st.markdown("**Technical Interview**")
    st.write("Programming, DSA and technical concepts.")

with col3:
    st.markdown("**Project-Based Interview**")
    st.write("Explain and defend your academic projects.")

st.info(
    "Current version: Dashboard prototype. "
    "AI question generation and voice interaction "
    "will be added in upcoming development phases."
)
