# AI-Interview-Pro

AI-powered mock interview platform with voice interaction and automated feedback.

## Requirements

- Python 3
- [Ollama](https://ollama.com/download), installed and running
- An internet connection (for the interviewer's voice and speech-to-text)
- A microphone (optional, you can type your answers)

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Subham936/AI-Interview-Pro.git
   cd AI-Interview-Pro
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # Mac/Linux
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Download the AI model:

   ```bash
   ollama pull llama3.2:3b
   ```

## Run

```bash
streamlit run app.py
```