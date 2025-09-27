"""
AI Crew module for Straw Hat AI Crew
Contains the core AI functionality and agent management
"""

import random
import os
from datetime import datetime
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider
from dotenv import load_dotenv
from config import CREW_MEMBERS, LUFFY_LINES, APP_SETTINGS

load_dotenv()  # Load environment variables from .env file



class StrawHatAI:
    """Main AI crew management class"""

    def __init__(self):
        self.chat_session = {"conversation_history": [], "interaction_count": 0}
        self.agents = {}

        # Check API key is available
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is not set")

        # Debug: Show first and last few characters of API key
        print(f"Google API Key loaded: {api_key[:10]}...{api_key[-10:]}")

        # Create Google provider and model
        provider = GoogleProvider(api_key=api_key)
        self.model = GoogleModel(APP_SETTINGS["ai_model"], provider=provider)
        self._create_agents()

    def _create_agents(self):
        """Create PydanticAI agents for each crew member"""
        for key, member in CREW_MEMBERS.items():
            system_prompt = self._build_system_prompt(member)

            agent = Agent(
                model=self.model,
                system_prompt=system_prompt,
                retries=2
            )

            self.agents[key] = {"agent": agent, "member": member}

    def _build_system_prompt(self, member):
        """Build system prompt for crew member"""
        return f"""You are {member['name']}, the {member['role']} of the Straw Hat Pirates.

PERSONALITY: {member['personality']}
SPECIALTIES: {', '.join(member['specialties'])}
CATCHPHRASES: {', '.join(member['catchphrases'])}

Guidelines:
- Stay in character as {member['name']}
- Keep responses 2-3 sentences max
- Start with your emoji {member['emoji']}
- Use catchphrases naturally
- Be helpful while staying in character"""

    def select_agent(self, user_message: str) -> str:
        """Select best agent based on user message content"""
        message_lower = user_message.lower()

        # Specific routing rules (checked first)
        routing_rules = {
            'zoro': ['calculate', 'math', 'solve', 'equation', 'number', 'square root', 'plus', 'minus', 'multiply', 'divide'],
            'nami': ['plan', 'strategy', 'organize', 'schedule', 'budget', 'best way', 'how to learn'],
            'robin': ['history', 'explain', 'summarize', 'ancient', 'war', 'happened', 'about', 'egypt', 'world war'],
            'usopp': ['joke', 'story', 'fun', 'adventure', 'tale', 'funny', 'make up'],
            'sanji': ['food', 'cook', 'recipe', 'dinner', 'meal', 'eat', 'kitchen']
        }

        # Check routing rules first (more specific)
        for agent_key, keywords in routing_rules.items():
            if any(word in message_lower for word in keywords):
                return agent_key

        # Check specialties as fallback
        for key, member in CREW_MEMBERS.items():
            if any(specialty in message_lower for specialty in member['specialties']):
                return key

        return 'usopp'  # Default to storyteller

    async def get_response(self, user_message: str) -> tuple[str, str, str]:
        """Get AI response from selected crew member"""
        selected_key = self.select_agent(user_message)
        member = CREW_MEMBERS[selected_key]

        try:
            # Build context from recent conversations
            context = self._build_context()

            # Get AI response
            result = await self.agents[selected_key]["agent"].run(
                f"{context}User: {user_message}"
            )
            # Extract response from AgentRunResult
            if hasattr(result, 'output'):
                response = result.output
            elif hasattr(result, 'data'):
                response = result.data
            elif hasattr(result, 'content'):
                response = result.content
            elif hasattr(result, 'text'):
                response = result.text
            elif hasattr(result, 'message'):
                response = result.message
            else:
                # Extract from string representation if needed
                result_str = str(result)
                if "output=" in result_str:
                    # Extract from AgentRunResult(output='...') format
                    start = result_str.find("output='") + 8
                    end = result_str.rfind("')")
                    if start > 7 and end > start:
                        response = result_str[start:end]
                    else:
                        response = result_str
                else:
                    response = result_str

        except Exception as e:
            error_msg = str(e)
            if "401" in error_msg or "authentication" in error_msg.lower():
                response = f"{member['emoji']} {member['name']}: *nervous* API key issue! Check your OpenAI API key and billing status."
            elif "quota" in error_msg.lower() or "limit" in error_msg.lower():
                response = f"{member['emoji']} {member['name']}: *worried* Looks like you've hit your API usage limit!"
            else:
                response = f"{member['emoji']} {member['name']}: *nervous* Something went wrong... {error_msg[:100]}!"

        # Save to conversation history
        self._save_conversation(user_message, member, response)

        # Generate Luffy's delegation line
        luffy_line = self._generate_luffy_line(member['name'])

        return luffy_line, response, member['color']

    def _build_context(self) -> str:
        """Build conversation context from recent history"""
        context = ""
        if self.chat_session["conversation_history"]:
            recent = self.chat_session["conversation_history"][-2:]
            context = "Recent context:\n"
            for convo in recent:
                context += f"User: {convo['user_message']}\nResponse: {convo['response']}\n"
            context += "\nCurrent:\n"
        return context

    def _save_conversation(self, user_message: str, member: dict, response: str):
        """Save conversation to history"""
        self.chat_session["conversation_history"].append({
            "user_message": user_message,
            "timestamp": datetime.now().isoformat(),
            "selected_agent": f"{member['emoji']} {member['name']}",
            "response": response
        })
        self.chat_session["interaction_count"] += 1

    def _generate_luffy_line(self, member_name: str) -> str:
        """Generate Luffy's delegation line"""
        template = random.choice(LUFFY_LINES)
        return f"🪙 Luffy: {template.format(name=member_name)}"

    def get_stats(self) -> dict:
        """Get conversation statistics"""
        return {
            "total_interactions": self.chat_session["interaction_count"],
            "messages_in_history": len(self.chat_session["conversation_history"])
        }

    def clear_history(self):
        """Clear conversation history"""
        self.chat_session = {"conversation_history": [], "interaction_count": 0}