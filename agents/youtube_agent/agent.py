import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from agents.agent import BaseAgent
from agents.youtube_agent.tools import search_videos, get_channel_info, get_trending_videos
from agents.youtube_agent.prompts import get_youtube_system_prompt, get_user_input_prompt


class YouTubeAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="YouTube Agent")
        self.setup_tools()
    
    def setup_tools(self):
        # Register search_videos tool
        search_tool = {
            "type": "function",
            "function": {
                "name": "search_videos",
                "description": "Search for YouTube videos by query and category",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "Search query for videos"
                        },
                        "category": {
                            "type": "string",
                            "description": "Category filter (e.g., 'programming', 'web development', 'tutorial', 'all')",
                            "default": "all"
                        }
                    },
                    "required": ["query"]
                }
            }
        }
        self.register_tool(search_tool, search_videos)
        
        # Register get_channel_info tool
        channel_tool = {
            "type": "function",
            "function": {
                "name": "get_channel_info",
                "description": "Get information about a YouTube channel",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "channel_name": {
                            "type": "string",
                            "description": "Name of the YouTube channel"
                        }
                    },
                    "required": ["channel_name"]
                }
            }
        }
        self.register_tool(channel_tool, get_channel_info)
        
        # Register get_trending_videos tool
        trending_tool = {
            "type": "function",
            "function": {
                "name": "get_trending_videos",
                "description": "Get trending videos in a specific category",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "category": {
                            "type": "string",
                            "description": "Category for trending videos (e.g., 'programming', 'web development')",
                            "default": "programming"
                        }
                    }
                }
            }
        }
        self.register_tool(trending_tool, get_trending_videos)


if __name__ == "__main__":
    agent = YouTubeAgent()
    
    print("=" * 50)
    print("YouTube Agent Started")
    print("=" * 50)
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("YouTube Agent: Goodbye!")
            break
        
        if not user_input:
            continue
        
        response = agent.chat(user_input)
        print(f"\nYouTube Agent: {response}")
