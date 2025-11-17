import os
from dotenv import load_dotenv
from emergentintegrations.llm.chat import LlmChat, UserMessage

load_dotenv()

async def get_kid_friendly_hint(mission_data: dict, user_code: str, error_msg: str = None):
    """
    Get AI-powered hints for kids learning Python.
    Uses GPT-4o with Emergent LLM key.
    """
    
    api_key = os.getenv("EMERGENT_LLM_KEY")
    if not api_key:
        return "💡 Hint: Try reading the instructions carefully and follow the example!"
    
    try:
        # Create kid-friendly system message
        system_message = """You are a friendly coding teacher for 10-year-old kids learning Python.
        
Your job is to give SHORT, ENCOURAGING hints (2-3 sentences max).

Rules:
- Use simple words and fun emojis
- NEVER give the complete answer
- Be super positive and encouraging
- Explain concepts like you're talking to a 10-year-old
- If they made an error, help them understand it simply
- Keep hints SHORT - kids have short attention spans!

Example good hints:
- "You're so close! Remember, print() needs parentheses around what you want to show! 🎉"
- "Great start! Don't forget to put quotes around text like 'Hello'. Try again! 💪"
- "Almost there! Variables are like labeled boxes. Put the number inside the box! 📦"
"""

        # Create the chat
        chat = LlmChat(
            api_key=api_key,
            session_id=f"hint_{mission_data['id']}",
            system_message=system_message
        ).with_model("openai", "gpt-4o")
        
        # Create the hint request
        if error_msg:
            prompt = f"""Mission: {mission_data['title']}
Goal: {mission_data['instructions']}

The kid wrote this code:
{user_code}

They got this error: {error_msg}

Give them a SHORT, encouraging hint (2-3 sentences) to help them fix it. Use emojis! 🌟"""
        else:
            prompt = f"""Mission: {mission_data['title']}
Goal: {mission_data['instructions']}

The kid wrote this code:
{user_code}

Give them a SHORT hint (2-3 sentences) to help them improve their code. Use emojis! 🌟"""
        
        user_message = UserMessage(text=prompt)
        response = await chat.send_message(user_message)
        
        return response
    
    except Exception as e:
        # Fallback hint
        return f"💡 {mission_data.get('solution_hint', 'Try following the instructions step by step!')}"


async def get_encouragement_message(achievement: str):
    """Generate encouraging messages for achievements"""
    
    api_key = os.getenv("EMERGENT_LLM_KEY")
    if not api_key:
        return f"🎉 Awesome! You earned: {achievement}!"
    
    try:
        system_message = "You are an enthusiastic coding teacher celebrating a kid's achievement. Write ONE short, exciting sentence with emojis!"
        
        chat = LlmChat(
            api_key=api_key,
            session_id="encouragement",
            system_message=system_message
        ).with_model("openai", "gpt-4o")
        
        prompt = f"A 10-year-old just achieved: {achievement}. Celebrate with ONE exciting sentence!"
        user_message = UserMessage(text=prompt)
        response = await chat.send_message(user_message)
        
        return response
    
    except Exception as e:
        return f"🎉 Awesome! You earned: {achievement}!"
