from src.assistant.llm import LLMClient
from src.assistant.prompts import SYSTEM_PROMPT


def main():
    llm = LLMClient()

    print("Dev agent started. Type 'exit' to quit.\n")

    while True:
        user_input = input("you> ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break

        reply = llm.ask(SYSTEM_PROMPT, user_input)
        print(f"\nassistant> {reply}\n")


if __name__ == "__main__":
    main()