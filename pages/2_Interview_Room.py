import io
import re
import subprocess
import base64
from pathlib import Path

import imageio_ffmpeg
import speech_recognition as sr
import streamlit as st
import streamlit.components.v1 as components
from streamlit_mic_recorder import mic_recorder

from ai_engine import generate_questions, evaluate_answer
from voice_engine import generate_speech


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = PROJECT_DIR / "assets"
AVATAR_PATH = ASSETS_DIR / "interviewer_avatar.png"
TALKING_AVATAR_PATH = ASSETS_DIR / "interviewer_talking.gif"


st.set_page_config(
    page_title="AI Interview Room",
    page_icon="AI",
    layout="wide"
)

st.title("AI Interview Room")
st.caption("Your AI-powered placement interview")


# Convert recorded audio into text
def convert_speech_to_text(audio_bytes):
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

    result = subprocess.run(
        [
            ffmpeg_path,
            "-y",
            "-i", "pipe:0",
            "-f", "wav",
            "-acodec", "pcm_s16le",
            "-ac", "1",
            "-ar", "16000",
            "pipe:1"
        ],
        input=audio_bytes,
        capture_output=True,
        check=True
    )

    wav_buffer = io.BytesIO(result.stdout)
    recognizer = sr.Recognizer()

    with sr.AudioFile(wav_buffer) as source:
        recorded_audio = recognizer.record(source)

    return recognizer.recognize_google(recorded_audio)


# Check interview configuration
config = st.session_state.get("interview_config")

if not isinstance(config, dict) or not config:
    st.warning("Please complete and save your Interview Setup first.")
    st.page_link(
        "pages/1_Interview_Setup.py",
        label="Go to Interview Setup"
    )
    st.stop()


# Initialize session variables
defaults = {
    "interview_active": False,
    "interview_completed": False,
    "interview_questions": [],
    "current_question_index": 0,
    "interview_results": [],
    "current_feedback": None,
    "answer_submitted": False,
    "spoken_question_index": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Convert AI-generated text into a question list
def parse_questions(raw_text):
    questions = []

    for line in raw_text.splitlines():
        line = line.strip()

        if not line:
            continue

        line = re.sub(
            r"^\s*(?:\d+[\).:-]|[-*])\s*",
            "",
            line
        )

        if line:
            questions.append(line)

    return questions


# Candidate information
st.subheader("Candidate Information")

col1, col2, col3 = st.columns(3)

col1.metric("Candidate", config["name"])
col2.metric("Job Role", config["job_role"])
col3.metric("Difficulty", config["difficulty"])

st.divider()


# Start interview
if (
    not st.session_state.interview_active
    and not st.session_state.interview_completed
):
    st.subheader("Ready for your interview?")

    st.write(
        "Your AI interviewer will generate five questions "
        "based on your selected interview preferences."
    )

    if st.button("Start Interview", type="primary"):
        with st.spinner("AI is preparing your interview questions..."):
            try:
                raw_questions = generate_questions(
                    job_role=config["job_role"],
                    difficulty=config["difficulty"],
                    category=config["interview_type"],
                    count=5
                )

                questions = parse_questions(raw_questions)

                if not questions:
                    st.error("The AI did not generate valid questions.")
                    st.stop()

                st.session_state.interview_questions = questions
                st.session_state.current_question_index = 0
                st.session_state.interview_results = []
                st.session_state.current_feedback = None
                st.session_state.answer_submitted = False
                st.session_state.interview_active = True
                st.session_state.spoken_question_index = None

                st.rerun()

            except Exception as e:
                st.error(f"Could not start interview: {e}")


# Active interview
if st.session_state.interview_active:
    questions = st.session_state.interview_questions
    index = st.session_state.current_question_index
    total = len(questions)

    if not questions or index >= total:
        st.error("No interview question is currently available.")
        st.session_state.interview_active = False
        st.stop()

    st.subheader("Your AI Interviewer")

    # Render the animated GIF in HTML. Streamlit's st.image can show
    # only a still frame for GIFs in some versions, so use an HTML img tag.
    if TALKING_AVATAR_PATH.is_file():
        gif_base64 = base64.b64encode(
            TALKING_AVATAR_PATH.read_bytes()
        ).decode("utf-8")

        avatar_html = f"""
        <div style="display:flex; justify-content:center; width:100%;">
            <img
                src="data:image/gif;base64,{gif_base64}"
                alt="AI Interviewer speaking"
                style="width:min(100%, 400px); height:auto; display:block;"
            />
        </div>
        """
        components.html(avatar_html, height=330, scrolling=False)
        st.caption("AI Interviewer")
    elif AVATAR_PATH.is_file():
        st.image(
            str(AVATAR_PATH),
            caption="AI Interviewer",
            width=400
        )
    else:
        st.warning(
            "The interviewer avatar image was not found. "
            "Check that it is saved as assets/interviewer_avatar.png "
            "and assets/interviewer_talking.gif."
        )

    st.progress((index + 1) / total)
    st.write(f"Question {index + 1} of {total}")
    st.info(questions[index])

    # Generate spoken AI question
    spoken_index = st.session_state.get("spoken_question_index")

    if spoken_index != index:
        with st.spinner("AI interviewer is preparing to speak..."):
            try:
                audio_path = ASSETS_DIR / f"question_{index}.mp3"
                ASSETS_DIR.mkdir(parents=True, exist_ok=True)

                generate_speech(
                    questions[index],
                    str(audio_path)
                )

                st.session_state.spoken_question_index = index

            except Exception as e:
                st.error(f"Voice generation failed: {e}")

    # Play AI interviewer's voice
    audio_path = ASSETS_DIR / f"question_{index}.mp3"

    if (
        st.session_state.get("spoken_question_index") == index
        and audio_path.is_file()
    ):
        st.audio(
            str(audio_path),
            format="audio/mp3",
            autoplay=True
        )

    st.divider()

    # Candidate voice answer
    st.subheader("Record Your Answer")
    st.write("Click Start Recording, speak your answer, and then stop recording.")

    if not st.session_state.answer_submitted:
        audio = mic_recorder(
            start_prompt="Start Recording",
            stop_prompt="Stop Recording",
            key=f"microphone_{index}",
            use_container_width=True
        )

        if audio:
            st.success("Recording captured successfully!")
            st.audio(audio["bytes"])

            if st.button("Convert Speech to Text", key=f"convert_{index}"):
                try:
                    with st.spinner("Converting your speech into text..."):
                        recognized_text = convert_speech_to_text(
                            audio["bytes"]
                        )

                    if recognized_text.strip():
                        st.session_state[f"answer_{index}"] = recognized_text
                        st.success("Speech converted successfully!")
                        st.rerun()
                    else:
                        st.warning("No speech was detected.")

                except sr.UnknownValueError:
                    st.warning(
                        "Could not understand your speech. Please try again."
                    )

                except sr.RequestError as e:
                    st.error(f"Speech recognition error: {e}")

                except subprocess.CalledProcessError as e:
                    st.error("Audio conversion failed.")
                    error_text = e.stderr.decode(errors="replace") if e.stderr else ""
                    if error_text:
                        st.code(error_text)

                except Exception as e:
                    st.error(f"Error converting speech: {e}")

    # Answer input
    st.subheader("Your Answer")

    answer = st.text_area(
        "Type your answer or edit the recognized speech:",
        height=180,
        placeholder="Your answer will appear here after speech conversion...",
        key=f"answer_{index}",
        disabled=st.session_state.answer_submitted
    )

    # Submit answer
    if not st.session_state.answer_submitted:
        if st.button("Submit Answer", type="primary"):
            if not answer.strip():
                st.warning("Please record or type your answer first.")
            else:
                with st.spinner("AI is evaluating your answer..."):
                    try:
                        feedback = evaluate_answer(
                            question=questions[index],
                            answer=answer,
                            job_role=config["job_role"]
                        )

                        st.session_state.interview_results.append({
                            "question": questions[index],
                            "answer": answer,
                            "feedback": feedback
                        })

                        st.session_state.current_feedback = feedback
                        st.session_state.answer_submitted = True

                        st.rerun()

                    except Exception as e:
                        st.error(f"Evaluation failed: {e}")

    # Display feedback
    if st.session_state.answer_submitted:
        feedback = st.session_state.current_feedback

        st.divider()
        st.subheader("AI Evaluation")

        st.metric(
            "Answer Score",
            f"{feedback['score']}/10"
        )

        st.subheader("Strengths")
        for item in feedback["strengths"]:
            st.write(f"- {item}")

        st.subheader("Areas to Improve")
        for item in feedback["weaknesses"]:
            st.write(f"- {item}")

        st.subheader("Suggestions")
        for item in feedback["suggestions"]:
            st.write(f"- {item}")

        if index < total - 1:
            if st.button("Next Question", type="primary"):
                st.session_state.current_question_index += 1
                st.session_state.current_feedback = None
                st.session_state.answer_submitted = False
                st.rerun()
        else:
            if st.button("Complete Interview", type="primary"):
                st.session_state.interview_active = False
                st.session_state.interview_completed = True
                st.rerun()


# Interview completed
if st.session_state.interview_completed:
    st.success("Interview completed successfully!")
    st.subheader("Interview Summary")

    st.write(
        f"You answered {len(st.session_state.interview_results)} "
        "interview questions."
    )

    st.write(
        "Your answers and AI feedback are available for the "
        "performance report."
    )

    st.page_link(
        "pages/3_Performance_Report.py",
        label="View Performance Report",
        icon=":material/assessment:"
    )

    if st.button("Start a New Interview"):
        st.session_state.interview_active = False
        st.session_state.interview_completed = False
        st.session_state.interview_questions = []
        st.session_state.interview_results = []
        st.session_state.spoken_question_index = None
        st.session_state.current_question_index = 0
        st.session_state.current_feedback = None
        st.session_state.answer_submitted = False

        st.rerun()
