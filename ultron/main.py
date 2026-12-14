
import os
import subprocess

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL = os.path.join(BASE, "models", "qwen2.5-0.5b-instruct-q3_k_m.gguf")
AI = os.path.join(BASE, "llama.cpp", "build", "bin", "llama-completion")

SYSTEM = """You are ULTRON, a helpful personal AI assistant.
You were created by Gurudeep Maurya.
Your name is ULTRON. Never invent a fictional origin or family.
Answer clearly, accurately and briefly.
Reply in Hindi when the user writes Hindi.
Reply in English when the user writes English.
If you do not know something, say so honestly."""


def banner():
    os.system("clear")
    print(RED + r"""
 _   _ _   _____ ____   ___  _   _
| | | | | |_   _|  _ \ / _ \| \ | |
| | | | |   | | | |_) | | | |  \| |
| |_| | |___| | |  _ <| |_| | |\  |
 \___/|_____|_| |_| \_\\___/|_| \_|
    """ + RESET)
    print(GREEN + "ULTRON TERMUX EDITION" + RESET)
    print("Created by Gurudeep Maurya")
    print("-" * 35)


def ai_chat():
    if not os.path.isfile(MODEL) or not os.path.isfile(AI):
        print("ULTRON: Model or AI engine not found.")
        input("\nEnter to continue...")
        return

    os.system("clear")
    print(RED + "ULTRON AI CHAT" + RESET)
    print("-" * 35)
    print("ULTRON is ready.")
    print("Type /bye to return to menu.\n")

    while True:
        try:
            question = input("You: ").strip()

            if question.lower() == "/bye":
                print("\nULTRON: Returning to main menu...")
                break

            if not question:
                continue

            result = subprocess.run(
                [
                    AI,
                    "-m", MODEL,
                    "-c", "512",
                    "-t", "2",
                    "-n", "100",
                    "-sys", SYSTEM,
                    "-p", question,
                    "-no-cnv",
                    "--no-display-prompt",
                    "--verbosity", "0",
                    "--simple-io"
                ],
                cwd=BASE,
                capture_output=True,
                text=True
            )

            answer = result.stdout.strip()
            print("\nULTRON:", answer if answer else "I could not generate a reply.")
            print()

        except (KeyboardInterrupt, EOFError):
            print("\nReturning to main menu...")
            break
        except Exception as error:
            print("\nULTRON Error:", error)
            break


def main():
    while True:
        banner()
        print("1. AI Chat")
        print("2. Voice Assistant")
        print("3. AI Model")
        print("4. Memory")
        print("5. Settings")
        print("0. Exit")

        choice = input("\nSelect option: ").strip()

        if choice == "1":
            ai_chat()
        elif choice == "2":
            print("\nVoice Assistant: Coming soon.")
            input("Enter to continue...")
        elif choice == "3":
            print("\nQwen 2.5 0.5B")
            print("Model:", "Available" if os.path.isfile(MODEL) else "Not found")
            input("Enter to continue...")
        elif choice == "4":
            print("\nMemory feature: Coming soon.")
            input("Enter to continue...")
        elif choice == "5":
            print("\nSettings: Coming soon.")
            input("Enter to continue...")
        elif choice == "0":
            print("\nULTRON: Goodbye!")
            break
        else:
            input("\nInvalid option. Press Enter...")


if __name__ == "__main__":
    main()

