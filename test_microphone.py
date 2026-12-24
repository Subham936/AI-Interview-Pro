
import streamlit as st
import speech_recognition as sr
from streamlit_mic_recorder import mic_recorder
import imageio_ffmpeg
import subprocess
import io

st.set_page_config(page_title="Microphone Test")

st.title("AI Interview Pro - Microphone Test")

st.write("Click the microphone button and speak.")

audio = mic_recorder(
    start_prompt="Start Recording",
    stop_prompt="Stop Recording",
    key="microphone_test"
)

if audio:
    st.success("Recording captured successfully!")

    audio_bytes = audio["bytes"]
    st.audio(audio_bytes)

    if st.button("Convert Speech to Text"):

        try:
            ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

            # Convert recorded audio directly to PCM WAV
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

            with st.spinner("Recognizing your speech..."):
                recognized_text = recognizer.recognize_google(
                    recorded_audio
                )

            st.subheader("Recognized Speech")
            st.success(recognized_text)

        except sr.UnknownValueError:
            st.warning("Could not understand your speech.")

        except sr.RequestError as e:
            st.error(f"Speech recognition error: {e}")

        except subprocess.CalledProcessError as e:
            st.error("FFmpeg conversion failed.")
            st.code(e.stderr.decode(errors="replace"))

        except Exception as e:
            st.error(f"Error: {e}")
