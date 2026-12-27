from typing import Dict, Any, List
import random

def explain_concept(topic: str, difficulty: str = "beginner") -> Dict[str, Any]:
    """Explain a programming or general concept"""
    explanations = {
        "variables": "Variables are containers for storing data values. They have a name and a value.",
        "functions": "Functions are reusable blocks of code that perform a specific task.",
        "loops": "Loops allow you to execute a block of code multiple times.",
        "conditionals": "Conditionals use if/else statements to execute code based on conditions.",
        "api": "An API (Application Programming Interface) is a set of rules for software communication.",
        "database": "A database is an organized collection of structured data stored and accessed electronically.",
        "rest": "REST (Representational State Transfer) is an architectural style for designing networked applications.",
        "json": "JSON (JavaScript Object Notation) is a lightweight data interchange format."
    }
    
    topic_lower = topic.lower()
    explanation = explanations.get(topic_lower, f"I don't have a direct explanation for '{topic}', but I can help you learn about it!")
    
    return {
        "status": "success",
        "topic": topic,
        "difficulty": difficulty,
        "explanation": explanation
    }


def get_learning_resources(topic: str, resource_type: str = "all") -> Dict[str, Any]:
    """Get learning resources for a topic"""
    resources = {
        "python": [
            {"name": "Python Official Docs", "url": "https://docs.python.org", "type": "documentation"},
            {"name": "Real Python", "url": "https://realpython.com", "type": "tutorial"},
            {"name": "Python for Everybody", "url": "https://www.py4e.com", "type": "course"}
        ],
        "javascript": [
            {"name": "MDN Web Docs", "url": "https://mdn.mozilla.org", "type": "documentation"},
            {"name": "JavaScript.info", "url": "https://javascript.info", "type": "tutorial"},
            {"name": "freeCodeCamp", "url": "https://freecodecamp.org", "type": "course"}
        ],
        "web development": [
            {"name": "MDN Web Docs", "url": "https://mdn.mozilla.org", "type": "documentation"},
            {"name": "W3Schools", "url": "https://w3schools.com", "type": "tutorial"},
            {"name": "The Odin Project", "url": "https://theodinproject.com", "type": "course"}
        ]
    }
    
    topic_resources = resources.get(topic.lower(), [])
    
    if not topic_resources:
        return {
            "status": "success",
            "topic": topic,
            "message": f"No specific resources found for '{topic}'. Try searching for related topics.",
            "resources": []
        }
    
    return {
        "status": "success",
        "topic": topic,
        "resource_type": resource_type,
        "resources": topic_resources
    }


def generate_quiz_question(topic: str, difficulty: str = "beginner") -> Dict[str, Any]:
    """Generate a quiz question about a topic"""
    questions = {
        "python": {
            "beginner": [
                {"question": "What is the correct syntax to declare a variable in Python?", "answer": "variable_name = value"},
                {"question": "What keyword is used to create a function in Python?", "answer": "def"},
                {"question": "Which data type is used to store a collection of items in Python?", "answer": "list"}
            ]
        },
        "javascript": {
            "beginner": [
                {"question": "What keyword is used to declare a variable in JavaScript?", "answer": "var, let, or const"},
                {"question": "What method is used to log to the console in JavaScript?", "answer": "console.log()"},
                {"question": "What is the correct syntax for a JavaScript function?", "answer": "function functionName() {}"}
            ]
        }
    }
    
    topic_questions = questions.get(topic.lower(), {}).get(difficulty, [])
    
    if not topic_questions:
        return {
            "status": "error",
            "message": f"No questions available for {topic} at {difficulty} level"
        }
    
    selected = random.choice(topic_questions)
    return {
        "status": "success",
        "topic": topic,
        "difficulty": difficulty,
        "question": selected["question"],
        "hint": "Think about the official documentation"
    }
