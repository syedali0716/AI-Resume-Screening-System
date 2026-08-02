import os

from dotenv import load_dotenv

from resume_parser import extract_resume_text
from jd_matcher import evaluate_resume

load_dotenv()


def main():

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        print("Missing API Key")
        return

    pdf = input("Resume PDF Path: ")

    if not pdf:
        print("Empty path.")
        return

    try:
        resume = extract_resume_text(pdf)

    except Exception as e:
        print(e)
        return

    jd = input("\nPaste Job Description:\n")

    if not jd.strip():
        print("Job Description cannot be empty.")
        return

    try:
        result = evaluate_resume(resume, jd)

        print("\n========================")
        print(result)
        print("========================")

    except Exception as e:
        print("LLM Error:", e)


if _name_ == "_main_":
    main()