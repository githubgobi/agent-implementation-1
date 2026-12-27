# Local AI Agent System - Complete Setup Guide

## Prerequisites
- Python 3.8 or higher installed
- Ollama installed and running locally
- Qwen model downloaded in Ollama

## Installation Steps

### 1. Install Python Dependencies
Run the following command in the project directory:

\\\ash
pip install -r requirements.txt
\\\

Dependencies:
- ollama (Python client for Ollama)
- requests (HTTP library for API calls)
- python-dotenv (Environment variable management)
- pydantic (Data validation)

### 2. Verify Ollama is Running
Open PowerShell and check if Ollama is running:

\\\ash
ollama ps
\\\

You should see the qwen2 model running on http://localhost:11434

### 3. Configuration
The settings are configured in \config/settings.py\

Key settings:
- OLLAMA_HOST: http://localhost:11434 (default)
- OLLAMA_MODEL: qwen2:4b (default)
- LOGS_DIR: logs/ (auto-created)
- MEMORY_DIR: memory/ (auto-created)

## Running the Agents

### Option 1: Run All Agents with Menu Interface
\\\ash
python main.py
\\\

This starts an interactive menu where you can choose which agent to run.

### Option 2: Run Individual Agents

#### GitHub Agent
\\\ash
cd agents/github_agent
python agent.py
\\\

Features:
- Search repositories by query and language
- Get GitHub user information
- Find trending repositories

Example queries:
- "Find Python machine learning repositories"
- "Tell me about the user torvalds"
- "What are trending JavaScript projects?"

#### Learning Agent
\\\ash
cd agents/learning_agent
python agent.py
\\\

Features:
- Explain programming concepts
- Find learning resources
- Generate quiz questions

Example queries:
- "Explain variables in Python"
- "Find resources for learning JavaScript"
- "Generate a quiz question about functions"

#### YouTube Agent
\\\ash
cd agents/youtube_agent
python agent.py
\\\

Features:
- Search for videos
- Get channel information
- Find trending videos

Example queries:
- "Search for Python tutorials"
- "Tell me about the Tech with Tim channel"
- "What are trending programming videos?"

## Project Structure

\\\
local-ai-agent/
│
├── main.py                          # Main entry point with menu interface
├── requirements.txt                 # Python dependencies
│
├── config/
│   ├── __init__.py
│   └── settings.py                 # Configuration settings
│
├── agents/
│   ├── __init__.py
│   ├── agent.py                    # Base agent class
│   │
│   ├── github_agent/
│   │   ├── __init__.py
│   │   ├── agent.py               # GitHub agent implementation
│   │   ├── tools.py               # GitHub API tools
│   │   └── prompts.py             # System prompts
│   │
│   ├── learning_agent/
│   │   ├── __init__.py
│   │   ├── agent.py               # Learning agent implementation
│   │   ├── tools.py               # Learning tools
│   │   └── prompts.py             # System prompts
│   │
│   └── youtube_agent/
│       ├── __init__.py
│       ├── agent.py               # YouTube agent implementation
│       ├── tools.py               # YouTube tools
│       └── prompts.py             # System prompts
│
├── logs/                            # Agent logs (auto-created)
└── memory/                          # Conversation memory (auto-created)
\\\

## Troubleshooting

### Issue: "Connection refused" or "Cannot connect to Ollama"
Solution:
1. Verify Ollama is running: \ollama serve\
2. Check the OLLAMA_HOST in config/settings.py
3. Ensure port 11434 is not blocked

### Issue: "Model not found"
Solution:
1. Pull the Qwen model: \ollama pull qwen2:4b\
2. List available models: \ollama list\
3. Update OLLAMA_MODEL in config/settings.py if needed

### Issue: "Module not found" errors
Solution:
1. Ensure you're in the project root directory
2. Run: \pip install -r requirements.txt\
3. Verify Python PATH includes the project directory

## Customization

### Adding a New Tool to an Agent
1. Add the tool function to the agent's \	ools.py\
2. Register it in the agent's \__init__\ method using \egister_tool()\
3. Define the tool's schema with parameters and descriptions

### Creating a New Agent Type
1. Create a new folder: \gents/your_agent_name/\
2. Create \gent.py\, \	ools.py\, and \prompts.py\
3. Extend the BaseAgent class
4. Add it to the menu in \main.py\

## Environment Variables
You can set environment variables in a .env file:

\\\
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=qwen2:4b
LOG_LEVEL=INFO
GITHUB_API_KEY=your_key_here
YOUTUBE_API_KEY=your_key_here
\\\

## Notes
- Agents use tool calling to execute functions based on user input
- Conversation history is maintained within each agent session
- All agents connect to the same Ollama instance
- Logs are saved in the logs/ directory for debugging

## Support
For issues or questions, check the logs in the logs/ directory.
