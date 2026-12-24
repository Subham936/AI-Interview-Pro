
import streamlit as st

st.set_page_config(
    page_title="Performance Report",
    page_icon="PR",
    layout="wide"
)

st.title("Interview Performance Report")
st.caption("Your actual AI-generated interview evaluation")

# Check whether interview is completed
if not st.session_state.get("interview_completed", False):
    st.warning("Complete an interview to view your performance report.")
    st.page_link(
        "pages/2_Interview_Room.py",
        label="Go to Interview Room"
    )
    st.stop()

config = st.session_state.interview_config
results = st.session_state.interview_results

if not results:
    st.warning("No interview answers were recorded.")
    st.stop()

# Calculate overall score
total_score = sum(
    item["feedback"]["score"] for item in results
)

maximum_score = len(results) * 10

overall_score = round(
    (total_score / maximum_score) * 100
) if maximum_score else 0

# Candidate details
st.subheader("Candidate Details")

col1, col2, col3 = st.columns(3)

col1.metric("Candidate", config["name"])
col2.metric("Job Role", config["job_role"])
col3.metric("Questions Answered", len(results))

st.divider()

# Overall performance
st.subheader("Overall Performance")

st.metric(
    "Overall Score",
    f"{overall_score}/100"
)

st.progress(overall_score / 100)

if overall_score >= 80:
    st.success("Excellent performance! Keep improving your skills.")
elif overall_score >= 60:
    st.info("Good performance. There is room for improvement.")
else:
    st.warning("More practice is recommended.")

st.divider()

# Individual question results
st.subheader("Question-wise Evaluation")

all_strengths = []
all_weaknesses = []
all_suggestions = []

for index, item in enumerate(results):

    feedback = item["feedback"]

    all_strengths.extend(feedback.get("strengths", []))
    all_weaknesses.extend(feedback.get("weaknesses", []))
    all_suggestions.extend(feedback.get("suggestions", []))

    with st.expander(
        f"Question {index + 1} - Score: {feedback['score']}/10"
    ):

        st.markdown("**Question**")
        st.write(item["question"])

        st.markdown("**Your Answer**")
        st.write(item["answer"])

        st.markdown("**Strengths**")
        for point in feedback.get("strengths", []):
            st.write(f"- {point}")

        st.markdown("**Weaknesses**")
        for point in feedback.get("weaknesses", []):
            st.write(f"- {point}")

        st.markdown("**Suggestions**")
        for point in feedback.get("suggestions", []):
            st.write(f"- {point}")

st.divider()

# Overall strengths and improvements
st.subheader("Your Strengths")

if all_strengths:
    for item in dict.fromkeys(all_strengths):
        st.write(f"- {item}")
else:
    st.write("No strengths recorded.")

st.subheader("Areas for Improvement")

if all_weaknesses:
    for item in dict.fromkeys(all_weaknesses):
        st.write(f"- {item}")
else:
    st.write("No weaknesses recorded.")

st.subheader("Recommended Actions")

if all_suggestions:
    for item in dict.fromkeys(all_suggestions):
        st.write(f"- {item}")
else:
    st.write("No suggestions recorded.")

st.divider()

st.caption(
    "Scores and feedback are AI-generated estimates for practice purposes, "
    "not a formal assessment of employability."
)

if st.button("Return to Dashboard"):
    st.switch_page("app.py")
