import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from agents.agent import BaseAgent
from agents.github_agent.tools import search_repositories, get_user_info, get_trending_repositories
from agents.github_agent.prompts import get_github_system_prompt, get_user_input_prompt


class GitHubAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="GitHub Agent")
        self.setup_tools()
    
    def setup_tools(self):
        # Register search_repositories tool
        search_tool = {
            "type": "function",
            "function": {
                "name": "search_repositories",
                "description": "Search for repositories on GitHub by query and optional programming language",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "Search query for repositories"
                        },
                        "language": {
                            "type": "string",
                            "description": "Optional programming language filter (e.g., 'python', 'javascript', 'go')"
                        }
                    },
                    "required": ["query"]
                }
            }
        }
        self.register_tool(search_tool, search_repositories)
        
        # Register get_user_info tool
        user_tool = {
            "type": "function",
            "function": {
                "name": "get_user_info",
                "description": "Get information about a GitHub user including their profile, followers, and public repositories",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "username": {
                            "type": "string",
                            "description": "GitHub username"
                        }
                    },
                    "required": ["username"]
                }
            }
        }
        self.register_tool(user_tool, get_user_info)
        
        # Register get_trending_repositories tool
        trending_tool = {
            "type": "function",
            "function": {
                "name": "get_trending_repositories",
                "description": "Get trending repositories for a specific programming language",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "language": {
                            "type": "string",
                            "description": "Programming language (e.g., 'python', 'javascript', 'java')",
                            "default": "python"
                        },
                        "since": {
                            "type": "string",
                            "description": "Trending period: 'daily', 'weekly', or 'monthly'",
                            "default": "daily"
                        }
                    }
                }
            }
        }
        self.register_tool(trending_tool, get_trending_repositories)


if __name__ == "__main__":
    agent = GitHubAgent()
    
    print("=" * 50)
    print("GitHub Agent Started")
    print("=" * 50)
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("GitHub Agent: Goodbye!")
            break
        
        if not user_input:
            continue
        
        response = agent.chat(user_input)
        print(f"\nGitHub Agent: {response}")
