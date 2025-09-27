"""
Data models for Straw Hat AI Crew
Contains Pydantic models for structured data
"""

from typing import List
from datetime import datetime
from pydantic import BaseModel

class CrewMember(BaseModel):
    """Model for crew member data"""
    name: str
    role: str
    emoji: str
    color: str
    personality: str
    specialties: List[str]
    catchphrases: List[str]

class ConversationContext(BaseModel):
    """Model for individual conversation entries"""
    user_message: str
    timestamp: datetime
    selected_agent: str
    response: str

class ChatSession(BaseModel):
    """Model for complete chat session data"""
    conversation_history: List[ConversationContext] = []
    interaction_count: int = 0