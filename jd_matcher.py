from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from prompts import SYSTEM_PROMPT

llm = ChatOpenAI(model="gpt-4o-mini")


def evaluate_resume(resume, jd):
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human",
         """
Resume:

{resume}

Job Description:

{jd}
""")
    ])

    chain = prompt | llm

    return chain.invoke({
        "resume": resume,
        "jd": jd
    }).content