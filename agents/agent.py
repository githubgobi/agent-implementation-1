import ollama
import json
import logging
from typing import Any, Callable, Dict, List, Optional
from config.settings import OLLAMA_HOST, OLLAMA_MODEL

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BaseAgent:
    """Base class for all AI agents"""

    def __init__(self, name: str, model: str = OLLAMA_MODEL):
        self.name = name
        self.model = model
        self.client = ollama.Client(host=OLLAMA_HOST)
        self.conversation_history = []
        self.tools: List[Dict[str, Any]] = []
        self.tool_functions: Dict[str, Callable] = {}

        logger.info(f"Initialized {name} agent with model {model}")

    def register_tool(self, tool_definition: Dict[str, Any], tool_function: Callable):
        """Register a tool that the agent can use"""
        self.tools.append(tool_definition)
        tool_name = tool_definition["function"]["name"]
        self.tool_functions[tool_name] = tool_function
        logger.info(f"Registered tool: {tool_name}")

    def chat(self, user_input: str, max_iterations: int = 5) -> str:
        """Send a message and handle tool calls"""
        self.conversation_history.append({
            "role": "user",
            "content": user_input
        })

        logger.info(f"User input: {user_input}")

        iteration = 0
        while iteration < max_iterations:
            iteration += 1

            # Call the LLM
            response = self.client.chat(
                model=self.model,
                messages=self.conversation_history,
                tools=self.tools if self.tools else None
            )

            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": response.message.content or ""
            })

            # Check if there are tool calls
            if hasattr(response.message, 'tool_calls') and response.message.tool_calls:
                tool_calls = response.message.tool_calls
                logger.info(f"Tool calls detected: {len(tool_calls)}")

                # Process each tool call
                for tool_call in tool_calls:
                    tool_name = tool_call.function.name
                    tool_args = tool_call.function.arguments

                    logger.info(f"Executing tool: {tool_name} with args: {tool_args}")

                    if tool_name in self.tool_functions:
                        try:
                            result = self.tool_functions[tool_name](**tool_args)

                            # Add tool result to history
                            self.conversation_history.append({
                                "role": "tool",
                                "content": json.dumps(result) if not isinstance(result, str) else result
                            })

                            logger.info(f"Tool result: {result}")
                        except Exception as e:
                            logger.error(f"Error executing tool {tool_name}: {str(e)}")
                            self.conversation_history.append({
                                "role": "tool",
                                "content": f"Error: {str(e)}"
                            })
                    else:
                        logger.warning(f"Tool not found: {tool_name}")
                        self.conversation_history.append({
                            "role": "tool",
                            "content": f"Tool {tool_name} not found"
                        })
            else:
                # No more tool calls, return the response
                final_response = response.message.content
                logger.info(f"Agent response: {final_response}")
                return final_response

        logger.warning(f"Max iterations ({max_iterations}) reached")
        return "Max iterations reached. Could not complete the task."

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        logger.info(f"Cleared conversation history for {self.name}")

    def get_history(self) -> List[Dict[str, str]]:
        """Get conversation history"""
        return self.conversation_history
