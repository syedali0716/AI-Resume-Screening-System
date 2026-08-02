# AI Resume Screening System

## Project Overview

The AI Resume Screening System is a Python-based application that automates the process of analyzing resumes against a given Job Description (JD). The system extracts text from a PDF resume, identifies important candidate information, compares it with the job requirements using a Large Language Model (LLM), and generates an intelligent evaluation report.

The project is built using Python, LangChain, and the OpenAI API (or any equivalent LLM API).

---

## Features

- Upload Resume in PDF format
- Extract text from PDF resumes
- Identify candidate Skills
- Identify Education details
- Identify Work Experience
- Accept Job Description (JD) from the user
- Compare resume with Job Description
- Generate Resume Match Score
- Display Candidate Strengths
- Identify Missing Skills
- Provide Suggestions for Improvement
- Final Hiring Recommendation
- Secure API Key using .env
- Basic error handling for:
  - Invalid PDF
  - Missing Resume
  - Empty Job Description
  - Invalid API Key
  - Network Errors

---

## Technologies Used

- Python 3.13.9
- LangChain
- OpenAI API (GPT-4o-mini) / Gemini API
- pypdf (PDF Text Extraction)
- python-dotenv
- VS Code

---

## Project Structure


AI Resume Screening System/
│
├── app.py
├── resume_parser.py
├── jd_matcher.py
├── prompts.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
├── .env.example
├── sample_resumes/
│   └── sample_resume.pdf
└── screenshots/


---

## Installation

### Clone Repository

bash
git clone https://github.com/syedali0716/AI-Resume-Screening-System.git


Move into the project folder:

bash
cd AI-Resume-Screening-System


---

## Install Dependencies

bash
pip install -r requirements.txt


Or install manually:

bash
pip install langchain
pip install langchain-openai
pip install openai
pip install python-dotenv
pip install pypdf


---

## Configure API Key

Create a .env file.

Example:


OPENAI_API_KEY=*******


---

## Required Dependencies


langchain
langchain-openai
openai
python-dotenv
pypdf


---

## How to Run

Run the application:

bash
python app.py


The program will:

1. Ask for the Resume PDF path.
2. Extract text from the resume.
3. Ask for the Job Description.
4. Compare the resume with the Job Description.
5. Generate:
   - Resume Match Score
   - Candidate Strengths
   - Missing Skills
   - Suggestions for Improvement
  

## Future Enhancements

- Support DOCX resumes
- Multiple resume screening
- Resume ranking system
- ATS compatibility score
- Web interface using Streamlit or Flask
- Export report as PDF

---

## Author

Syed Ali