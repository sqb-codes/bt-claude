from core.claude_client import ClaudeClient
from pathlib import Path
from core.engineering_workflow import analyse_engineering_information
from core.conversation_manager import ConversationManager

def load_system_prompt():
    # Resolve the project root from this python file
    project_root = Path(__file__).resolve().parent
    prompt_path = project_root / "prompts" / "system_prompt.txt"

    if not prompt_path:
        raise FileNotFoundError(f"System prompt not found: {prompt_path}")

    return prompt_path.read_text(encoding="utf-8")


def main():
    print("===Buildwise AI===")

    try:
        claude = ClaudeClient()
        conversation = ConversationManager(claude)
        system_prompt = load_system_prompt()
        while True:
            user_task = input("Ask a question to Buildwise AI: ")
            if user_task == "exit" or user_task == "quit":
                break
            if user_task.lower() == "/reset":
                conversation.clear_history()

            answer = conversation.send_message(
                user_message=user_task,
                system_prompt=system_prompt
            )
            print("Buildwise AI: ")
            print(answer)

            print("Conversation message:")
            print(conversation.get_message_count())
            
    except (RuntimeError, ValueError) as err:
        print("Application error: ",err)

if __name__ == "__main__":
    main()