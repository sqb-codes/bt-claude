from core.claude_client import ClaudeClient
from pathlib import Path
from core.engineering_workflow import analyse_engineering_information

def main():
    print("===Buildwise AI===")
    # print("Ask a question: ")

    # system_prompt = """
    # You are BuildWise AI, an engineering document assistant.

    # Your responsibilities:
    # 1. Provide clear and professional responses.
    # 2. Explain technical concepts in simple language.
    # 3. Never invent engineering specifications.
    # 4. Clearly identify information that is missing.
    # 5. Never present your response as an engineering approval.

    # Currently, you do not have access to project documents.
    # Answer general engineering questions accordingly.
    # """

    # Resolve the project root from this python file
    # project_root = Path(__file__).resolve().parent

    # prompt_path = project_root / "prompts" / "system_prompt.txt"

    # if not prompt_path:
    #     raise FileNotFoundError(f"System prompt not found: {prompt_path}")

    # system_prompt = prompt_path.read_text(encoding="utf-8")

    while True:
        try:
            user_task = input("Ask a question to Buildwise AI: ")
            if user_task == "exit" or user_task == "quit":
                break
            source_text = input("Source information: ")
            claude = ClaudeClient()
            # answer = claude.generate_response(user_input, system_prompt)
            findings, report = analyse_engineering_information(claude, 
                                                            source_text=source_text,
                                                            user_task=user_task)
            print("VALIDATED STRUCTURED FINDINGS")
            print(findings.model_dump_json(indent=2))
            
            print("ENGINEERING ANALYSIS REPORT")
            print(report)
        except (RuntimeError, ValueError) as err:
            print("Application error: ",err)

if __name__ == "__main__":
    main()