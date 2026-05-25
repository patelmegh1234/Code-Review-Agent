import sys
from crewai import Crew
from agent import code_explainer
from task import code_explanation_task

crew = Crew(
    agents=[code_explainer],
    tasks=[code_explanation_task],
    verbose=False
)

def get_multiline_input(prompt):
    print(prompt)
    print("(Paste your code snippet, then type 'DONE' on a new line and press Enter)")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'DONE':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines).strip()

def main():
    print("========================================")
    print("Welcome to the Code Explainer Agent")
    print("========================================")
    
    code_input = get_multiline_input("\n--- ENTER CODE SNIPPET ---")
    if not code_input:
        print("No code provided. Exiting...")
        return
        
    print("\nAnalyzing Code...\n")
    try:
        result = crew.kickoff(inputs={
            "code": code_input
        })
        print("\n=== Result (Plain English Explanation) ===")
        print(result)
        print("==========================================\n")
    except Exception as e:
        print(f"\nAn error occurred: {e}\n")

if __name__ == "__main__":
    main()
