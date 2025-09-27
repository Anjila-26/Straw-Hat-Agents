"""
Utility functions for Straw Hat AI Crew
Contains helper functions and common utilities
"""

import os

def check_environment():
    """Check environment setup and display warnings"""
    messages = []

    if not os.getenv("GOOGLE_API_KEY"):
        messages.append("⚠️ GOOGLE_API_KEY not set - AI features may not work")
        messages.append("Get API key: https://aistudio.google.com/app/apikey")
        messages.append("Set it with: export GOOGLE_API_KEY='your-api-key-here'")

    return messages

def display_startup_info():
    """Display startup information and warnings"""
    env_messages = check_environment()

    if env_messages:
        print()
        for message in env_messages:
            print(message)
        print()

def validate_dependencies():
    """Validate that required dependencies are available"""
    try:
        import pydantic_ai
        import pydantic
        import dotenv
        return True
    except ImportError as e:
        print(f"Missing required dependencies: {e}")
        print("Install with: pip install pydantic-ai[openai] pydantic python-dotenv")
        return False

def format_error_message(error: Exception, context: str = "") -> str:
    """Format error message for display"""
    error_msg = str(error)
    if len(error_msg) > 100:
        error_msg = error_msg[:97] + "..."

    if context:
        return f"Error in {context}: {error_msg}"
    return f"Error: {error_msg}"

def sanitize_input(user_input: str) -> str:
    """Sanitize user input"""
    return user_input.strip()

def is_command(text: str) -> bool:
    """Check if text is a command"""
    return text.startswith('/') and len(text) > 1