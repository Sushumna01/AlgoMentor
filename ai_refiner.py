import os
from dotenv import load_dotenv
from google import genai

def ask_gemini(problem, messages=None, language="Python"):
    try:
        # Reload environment variables on every request to pick up changes without restarting
        load_dotenv(override=True)
        
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            return "⚠️ Gemini API key not found. Please add GEMINI_API_KEY to your .env file and make sure there are no spaces around the `=`."
        
        client = genai.Client(api_key=api_key)

        history_text = ""
        if messages:
            # We skip the very last message in 'messages' since we assume it's the current 'problem'
            # (which was appended right before calling detect_algorithm).
            for msg in messages[:-1]:
                role_label = "User" if msg["role"] == "user" else "Assistant"
                history_text += f"{role_label}: {msg['content']}\n"

        if not history_text:
            history_text = "No previous conversation."

        prompt = f"""
You are an expert Data Structures and Algorithms assistant.

Conversation History:
{history_text}

Analyze the following query. If it is a new problem:
1. Identify the most suitable algorithm.
2. Explain why.
3. Mention time complexity.
4. Mention edge cases.
If it is a follow-up question, use the conversation history to provide the correct answer.

IMPORTANT: When providing code examples or implementations, ALWAYS use the {language} programming language.

Current Query:
{problem}
"""

        response = client.models.generate_content_stream(
            model="gemini-2.5-flash", 
            contents=prompt
        )

        for chunk in response:
            if chunk.text:
                yield chunk.text

    except Exception as e:
        yield f"⚠️ Gemini Error: {str(e)}"