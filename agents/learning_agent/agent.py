import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from agents.agent import BaseAgent
from agents.learning_agent.tools import explain_concept, get_learning_resources, generate_quiz_question
from agents.learning_agent.prompts import get_learning_system_prompt, get_user_input_prompt


class LearningAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Learning Agent")
        self.setup_tools()
    
    def setup_tools(self):
        # Register explain_concept tool
        explain_tool = {
            "type": "function",
            "function": {
                "name": "explain_concept",
                "description": "Explain a programming or general concept at different difficulty levels",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "topic": {
                            "type": "string",
                            "description": "The concept or topic to explain"
                        },
                        "difficulty": {
                            "type": "string",
                            "description": "Difficulty level: 'beginner', 'intermediate', or 'advanced'",
                            "default": "beginner"
                        }
                    },
                    "required": ["topic"]
                }
            }
        }
        self.register_tool(explain_tool, explain_concept)
        
        # Register get_learning_resources tool
        resources_tool = {
            "type": "function",
            "function": {
                "name": "get_learning_resources",
                "description": "Find learning resources for a specific programming or general topic",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "topic": {
                            "type": "string",
                            "description": "The topic to find resources for (e.g., 'python', 'javascript', 'web development')"
                        },
                        "resource_type": {
                            "type": "string",
                            "description": "Type of resource: 'documentation', 'tutorial', 'course', or 'all'",
                            "default": "all"
                        }
                    },
                    "required": ["topic"]
                }
            }
        }
        self.register_tool(resources_tool, get_learning_resources)
        
        # Register generate_quiz_question tool
        quiz_tool = {
            "type": "function",
            "function": {
                "name": "generate_quiz_question",
                "description": "Generate a quiz question to test knowledge on a topic",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "topic": {
                            "type": "string",
                            "description": "The topic for the quiz question"
                        },
                        "difficulty": {
                            "type": "string",
                            "description": "Difficulty level: 'beginner', 'intermediate', or 'advanced'",
                            "default": "beginner"
                        }
                    },
                    "required": ["topic"]
                }
            }
        }
        self.register_tool(quiz_tool, generate_quiz_question)


if __name__ == "__main__":
    agent = LearningAgent()
    
    print("=" * 50)
    print("Learning Agent Started")
    print("=" * 50)
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Learning Agent: Goodbye! Keep learning!")
            break
        
        if not user_input:
            continue
        
        response = agent.chat(user_input)
        print(f"\nLearning Agent: {response}")
