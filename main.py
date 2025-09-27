#!/usr/bin/env python3

"""
🏴‍☠️ Straw Hat AI Crew - Console Edition

A fun console chat app where you interact with Gemini-powered One Piece characters!
"""

import asyncio
from utils import validate_dependencies, display_startup_info
from console import run_console

def main():
    """Main entry point for the application"""
    print("🏴‍☠️ Straw Hat AI Crew 🏴‍☠️")
    print("Loading...")

    # Validate dependencies
    if not validate_dependencies():
        print("Cannot start application due to missing dependencies.")
        return

    # Display startup information and warnings
    display_startup_info()

    # Run console interface
    asyncio.run(run_console())

if __name__ == "__main__":
    main()