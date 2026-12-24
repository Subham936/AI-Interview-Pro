
import json
import ollama

MODEL_NAME = "llama3.2:3b"


# Generate interview questions
def generate_questions(job_role, difficulty, category, count=5):

    prompt = f"""
    You are a professional placement interviewer.

    Generate exactly {count} interview questions.

    Job Role: {job_role}
    Difficulty: {difficulty}
    Category: {category}

    Requirements:
    - Questions must match the selected job role.
    - Use clear professional language.
    - Avoid repeated questions.
    - Return numbered questions only.
    """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]


# Evaluate candidate answers
def evaluate_answer(question, answer, job_role):

    if not answer.strip():
        return {
            "score": 0,
            "strengths": [],
            "weaknesses": ["No answer provided."],
            "suggestions": ["Attempt the question."]
        }

    prompt = f"""
    You are a professional placement interviewer.

    Job Role: {job_role}
    Question: {question}
    Candidate Answer: {answer}

    Evaluate based on:
    1. Technical correctness
    2. Relevance
    3. Clarity
    4. Completeness

    Return ONLY valid JSON in this format:

    {{
        "score": 7,
        "strengths": ["Good explanation"],
        "weaknesses": ["Missing an example"],
        "suggestions": ["Add a practical example"]
    }}

    Rules:
    - Score must be an integer between 0 and 10.
    - Be fair and objective.
    - Do not include Markdown or text outside JSON.
    """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ],
        format="json"
    )

    try:
        result = json.loads(response["message"]["content"])

        score = max(0, min(10, int(result["score"])))

        return {
            "score": score,
            "strengths": result.get("strengths", []),
            "weaknesses": result.get("weaknesses", []),
            "suggestions": result.get("suggestions", [])
        }

    except (ValueError, TypeError, KeyError, json.JSONDecodeError):
        raise ValueError("AI returned an invalid evaluation.")
