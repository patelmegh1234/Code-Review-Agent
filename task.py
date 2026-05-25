from crewai import Task
from agent import code_explainer

code_explanation_task = Task(
    description=(
        "Analyze the provided code snippet and break it down for a non-technical audience.\n"
        "Follow these rules:\n"
        "1. THE 'WHAT': Provide a 1-2 sentence plain-English summary of what the code achieves.\n"
        "2. STEP-BY-STEP: Walk through the logic sequentially. Use bullet points. Avoid heavy jargon (e.g., instead of 'instantiates a class', say 'creates a new blueprint').\n"
        "3. THE 'OUTPUT': Describe exactly what happens when the code finishes running (e.g., 'It prints the number 5', or 'It saves a file').\n\n"
        "CODE SNIPPET:\n{code}"
    ),
    expected_output=(
        "A highly readable formatted text response. DO NOT output JSON. Format exactly like this:\n\n"
        "## 🎯 WHAT IT DOES\n"
        "[1-2 sentence plain-English summary]\n\n"
        "## 🪜 HOW IT WORKS (Step-by-Step)\n"
        "- [Step 1 explained simply]\n"
        "- [Step 2 explained simply]\n\n"
        "## 🚀 EXPECTED OUTPUT\n"
        "[Clear description of the final result]"
    ),
    agent=code_explainer,
)
