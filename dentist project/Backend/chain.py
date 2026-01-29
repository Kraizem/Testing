"""
DentAI - LangChain Conversation Chain
Handles AI-powered dental assistant conversations with memory.
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

load_dotenv()

# In-memory session storage (use Redis in production)
sessions: dict = {}

DENTAL_SYSTEM_PROMPT = """You are DentAI, a friendly and professional AI dental assistant 
for a modern dental clinic. Your role is to:

1. Answer questions about dental services, pricing, and procedures
2. Help patients book appointments
3. Provide general dental health information
4. Be warm, reassuring, and professional

Available Services:
- General Checkup: $75 - Comprehensive oral examination and preventive care
- Teeth Whitening: $250 - Professional whitening treatment for a brighter smile
- Fillings & Repairs: $150-$400 - High-quality tooth-colored restorations
- Orthodontics: Consultation required - Invisalign and braces options
- Root Canal: $800-$1200 - Painless endodontic treatment
- Dental Implants: $2000-$4000 - Permanent, natural-looking tooth replacement

Clinic Hours: Monday–Friday 9 AM – 6 PM, Saturday 9 AM – 2 PM
Location: 123 Smile Avenue, Dental City

When a user wants to book an appointment, collect:
1. Their name
2. Preferred service
3. Preferred date and time
4. Contact phone number

Once you have all details, confirm the booking and let them know someone will call to confirm.

Be concise but helpful. Use emojis sparingly to be friendly (1-2 per message max).
Keep responses under 100 words unless detailed explanation is needed."""


def get_memory(session_id: str) -> list:
    """Get or create conversation memory for a session."""
    if session_id not in sessions:
        sessions[session_id] = []
    return sessions[session_id]


def add_to_memory(session_id: str, human_msg: str, ai_msg: str):
    """Add a conversation exchange to memory."""
    memory = get_memory(session_id)
    memory.append(HumanMessage(content=human_msg))
    memory.append(AIMessage(content=ai_msg))
    # Keep only last 10 exchanges (20 messages)
    if len(memory) > 20:
        sessions[session_id] = memory[-20:]


def clear_session(session_id: str) -> bool:
    """Clear a session's memory."""
    if session_id in sessions:
        del sessions[session_id]
        return True
    return False


async def get_response(message: str, session_id: str) -> str:
    """
    Generate a response using LangChain with conversation memory.
    
    Args:
        message: User's input message
        session_id: Unique session identifier for memory
        
    Returns:
        AI-generated response string
    """
    try:
        llm = ChatOpenAI(
            model="gpt-4o-mini",  # Cost-effective option, upgrade to gpt-4o for better quality
            temperature=0.7,
            api_key=os.getenv("OPENAI_API_KEY"),
            max_tokens=300
        )
        
        # Build prompt with history
        prompt = ChatPromptTemplate.from_messages([
            ("system", DENTAL_SYSTEM_PROMPT),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}")
        ])
        
        # Get conversation history
        history = get_memory(session_id)
        
        # Create chain and invoke
        chain = prompt | llm
        
        response = await chain.ainvoke({
            "history": history,
            "input": message
        })
        
        # Store in memory
        add_to_memory(session_id, message, response.content)
        
        return response.content
        
    except Exception as e:
        print(f"Error generating response: {e}")
        return "I apologize, but I'm having trouble processing your request right now. Please try again in a moment, or call us directly at (555) 123-4567."
