import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from agents.github_agent import GitHubAgent
from agents.learning_agent import LearningAgent
from agents.youtube_agent import YouTubeAgent


def print_menu():
    print("\n" + "=" * 60)
    print("Local AI Agent Manager")
    print("=" * 60)
    print("1. GitHub Agent - Find repositories and explore developers")
    print("2. Learning Agent - Learn programming concepts")
    print("3. YouTube Agent - Find videos and channels")
    print("4. Exit")
    print("=" * 60)


def run_github_agent():
    print("\n[Starting GitHub Agent]\n")
    agent = GitHubAgent()
    
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ["exit", "quit", "back"]:
                print("GitHub Agent: Goodbye!")
                break
            
            if not user_input:
                continue
            
            print("\nGitHub Agent is processing your request...")
            response = agent.chat(user_input)
            print(f"\nGitHub Agent: {response}\n")
        except KeyboardInterrupt:
            print("\n\nAgent stopped by user.")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Please try again.\n")


def run_learning_agent():
    print("\n[Starting Learning Agent]\n")
    agent = LearningAgent()
    
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ["exit", "quit", "back"]:
                print("Learning Agent: Goodbye! Keep learning!")
                break
            
            if not user_input:
                continue
            
            print("\nLearning Agent is processing your request...")
            response = agent.chat(user_input)
            print(f"\nLearning Agent: {response}\n")
        except KeyboardInterrupt:
            print("\n\nAgent stopped by user.")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Please try again.\n")


def run_youtube_agent():
    print("\n[Starting YouTube Agent]\n")
    agent = YouTubeAgent()
    
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ["exit", "quit", "back"]:
                print("YouTube Agent: Goodbye!")
                break
            
            if not user_input:
                continue
            
            print("\nYouTube Agent is processing your request...")
            response = agent.chat(user_input)
            print(f"\nYouTube Agent: {response}\n")
        except KeyboardInterrupt:
            print("\n\nAgent stopped by user.")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Please try again.\n")


def main():
    print("Welcome to Local AI Agent System!")
    print("Using Ollama with Qwen model locally\n")
    
    while True:
        print_menu()
        choice = input("Select an agent (1-4): ").strip()
        
        if choice == "1":
            run_github_agent()
        elif choice == "2":
            run_learning_agent()
        elif choice == "3":
            run_youtube_agent()
        elif choice == "4":
            print("Thank you for using Local AI Agent System. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
