"""
Console module for Straw Hat AI Crew
Contains the terminal-based interface and console utilities
"""

import time
from ai_crew import StrawHatAI
from config import CREW_MEMBERS, Colors

def print_banner():
    """Display the welcome banner"""
    banner = f"""
{Colors.BOLD}{Colors.YELLOW}╔═════════════════════════════════╗
║                🏴‍☠️ STRAW HAT AI CREW 🏴‍☠️                       ║
║              Adventure Awaits on the Grand Line!            ║
╚═══════════════════════════════════════════════════════════════╝{Colors.END}

{Colors.CYAN}⚓ Welcome aboard the Thousand Sunny! ⚓{Colors.END}

{Colors.GREEN}🤖 AI Status: ACTIVE - Powered by Google Gemini 2.5 Flash{Colors.END}

{Colors.BOLD}🧠 Your AI-Enhanced Crew:{Colors.END}
{Colors.GREEN}⚔️  Zoro{Colors.END}     - Smart problem solving & calculations
{Colors.ORANGE}🧭 Nami{Colors.END}     - Intelligent planning & strategy
{Colors.PURPLE}📚 Robin{Colors.END}    - Deep knowledge & historical analysis
{Colors.BLUE}🎯 Usopp{Colors.END}    - Creative stories & entertainment
{Colors.RED}👨‍🍳 Sanji{Colors.END}    - Culinary expertise & recipes

{Colors.YELLOW}💡 Try asking: math problems, planning help, cooking ideas, stories, or history!{Colors.END}
"""

    print(banner)

def print_colored(text: str, color: str):
    """Print text with color"""
    print(f"{color}{text}{Colors.END}")

def typewriter_effect(text: str, color: str, delay: float = 0.03):
    """Print text with typewriter effect"""
    print(color, end='', flush=True)
    for char in text:
        print(char, end='', flush=True)
        if char in '.!?':
            time.sleep(delay * 3)
        else:
            time.sleep(delay)
    print(Colors.END)

def show_help():
    """Show help information"""
    help_text = f"""
{Colors.BOLD}{Colors.CYAN}📖 How to Use:{Colors.END}

{Colors.YELLOW}Commands:{Colors.END}
  {Colors.GREEN}/help{Colors.END}    - Show this help message
  {Colors.GREEN}/crew{Colors.END}    - Show crew member info
  {Colors.GREEN}/stats{Colors.END}   - Show conversation statistics
  {Colors.GREEN}/clear{Colors.END}   - Clear conversation history
  {Colors.GREEN}/quit{Colors.END}    - Exit the application

{Colors.YELLOW}Tips:{Colors.END}
  • Just type naturally! The crew will automatically select the best member
  • Ask specific questions to get the most relevant crew member
  • Each character remembers recent conversations for better context
  • Try different types of requests to meet all the crew members!

{Colors.YELLOW}Examples:{Colors.END}
  "Calculate 25 * 4 + 10"     → Zoro handles math
  "Plan my weekend"           → Nami creates strategies
  "Tell me about pirates"     → Robin shares knowledge
  "Tell me a funny story"     → Usopp spins tales
  "What should I cook?"       → Sanji suggests recipes
"""
    print(help_text)

def show_crew_info():
    """Show detailed crew member information"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}👥 Meet Your Crew:{Colors.END}\n")

    color_map = {
        "#4CAF50": Colors.GREEN,
        "#FFA500": Colors.ORANGE,
        "#9C27B0": Colors.PURPLE,
        "#2196F3": Colors.BLUE,
        "#FF7043": Colors.RED
    }

    for member in CREW_MEMBERS.values():
        color = color_map.get(member['color'], Colors.END)

        print(f"{color}{member['emoji']} {Colors.BOLD}{member['name']}{Colors.END} - {member['role']}")
        print(f"   {Colors.CYAN}Specialties:{Colors.END} {', '.join(member['specialties'])}")
        print(f"   {Colors.YELLOW}Personality:{Colors.END} {member['personality']}")
        print()

class ConsoleInterface:
    """Console interface manager"""

    def __init__(self):
        self.ai_crew = StrawHatAI()

    async def run(self):
        """Main console application loop"""
        print_banner()
        print(f"{Colors.CYAN}Type '/help' for commands, or just start chatting!{Colors.END}")
        print(f"{Colors.CYAN}Type '/quit' to exit the adventure.{Colors.END}\n")

        while True:
            try:
                # Get user input
                user_input = input(f"{Colors.BOLD}{Colors.BLUE}🧑‍💼 You: {Colors.END}").strip()

                if not user_input:
                    continue

                # Handle commands
                if await self._handle_command(user_input):
                    continue

                # Process AI response
                await self._process_message(user_input)

            except KeyboardInterrupt:
                print(f"\n\n{Colors.YELLOW}🏴‍☠️ Adventure ended! Thanks for sailing with us! ⚓{Colors.END}")
                break
            except EOFError:
                print(f"\n\n{Colors.YELLOW}🏴‍☠️ Adventure ended! Thanks for sailing with us! ⚓{Colors.END}")
                break

    async def _handle_command(self, user_input: str) -> bool:
        """Handle console commands, return True if command was processed"""
        command = user_input.lower()

        if command == '/quit':
            print(f"\n{Colors.YELLOW}🏴‍☠️ Thanks for sailing with the Straw Hat crew! See you on the Grand Line! ⚓{Colors.END}")
            return True

        elif command == '/help':
            show_help()
            return True

        elif command == '/crew':
            show_crew_info()
            return True

        elif command == '/stats':
            stats = self.ai_crew.get_stats()
            print(f"\n{Colors.CYAN}📊 Conversation Stats:{Colors.END}")
            print(f"   Total interactions: {stats['total_interactions']}")
            print(f"   Messages in history: {stats['messages_in_history']}")
            print()
            return True

        elif command == '/clear':
            self.ai_crew.clear_history()
            print(f"\n{Colors.GREEN}✨ Conversation history cleared!{Colors.END}\n")
            return True

        return False

    async def _process_message(self, user_input: str):
        """Process user message and get AI response"""
        print(f"\n{Colors.CYAN}🧠 Crew thinking...{Colors.END}")

        try:
            luffy_line, response, color = await self.ai_crew.get_response(user_input)

            # Show Luffy's delegation with typewriter effect
            print()
            typewriter_effect(luffy_line, Colors.HEADER, 0.02)

            # Small pause for dramatic effect
            time.sleep(0.5)

            # Show agent response with typewriter effect
            color_map = {
                "#4CAF50": Colors.GREEN,
                "#FFA500": Colors.ORANGE,
                "#9C27B0": Colors.PURPLE,
                "#2196F3": Colors.BLUE,
                "#FF7043": Colors.RED
            }
            color_code = color_map.get(color, Colors.END)
            typewriter_effect(response, color_code, 0.03)
            print()

        except KeyboardInterrupt:
            print(f"\n\n{Colors.YELLOW}Adventure interrupted! Use '/quit' to exit properly.{Colors.END}\n")
        except Exception as e:
            print(f"\n{Colors.RED}💥 Something went wrong: {str(e)}{Colors.END}\n")

async def run_console():
    """Run the console application"""
    console = ConsoleInterface()
    await console.run()