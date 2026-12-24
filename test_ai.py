
from ai_engine import generate_questions, evaluate_answer

print("Generating interview questions...\n")

questions = generate_questions(
    job_role="Python Developer",
    difficulty="Beginner",
    category="Technical",
    count=3
)

print(questions)

print("\nTesting answer evaluation...\n")

feedback = evaluate_answer(
    question="What is Python?",
    answer="Python is a high-level programming language.",
    job_role="Python Developer"
)

print(feedback)
