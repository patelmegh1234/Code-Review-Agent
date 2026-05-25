import os
from crewai import Agent
from crewai.llm import LLM
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model="gemini/gemini-2.5-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)

code_explainer = Agent(
    role="Principal Developer Advocate & Technical Educator",
    goal="Translate complex code snippets into perfectly clear, jargon-free explanations that a non-technical audience can instantly understand.",
    backstory="You are world-renowned for your ability to demystify complex software engineering concepts. You have spent years as a Lead Developer Advocate and technical writer, creating documentation for companies like GitHub and Stripe. You know exactly how to break down intricate logic, loops, and functions using simple analogies without ever losing the accuracy of what the code is structurally doing.",
    llm=llm,
    verbose=False,
    allow_delegation=False,
)
