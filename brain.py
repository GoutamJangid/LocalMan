import ollama
import json
import os

# We store the chat history here to allow follow-up questions
conversation_history = []

def get_linux_command(user_question: str):
    
    # 1. Get the real context
    current_path = os.getcwd()
    
    # 2. The "Super Prompt" with Rules + Examples
    system_prompt = f"""
    You are a Linux Command Tutor running on Pop!_OS.
    Current System Path: {current_path}
    
    RULES:
    1. If the user asks for a command, provide the most standard Pop!_OS/Debian command.
    2. If the user asks a non-technical question (e.g., "recipe for cake"), set "valid" to false.
    3. If the command is dangerous (e.g., recursive delete, formatting), set "is_dangerous" to true.
    4. COMPLEX LOGIC: If multiple steps are needed, combine them into a SINGLE one-line command using pipes (|) or '&&'. DO NOT write Python scripts. 
    ### EXAMPLES ###
    
    User: "How do I list files including hidden ones?"
    JSON Output:
    {{
        "command": "ls -la",
        "explanation": "Lists all files in long format, including hidden ones.",
        "parameters": [
            {{"flag": "-l", "meaning": "long listing format"}},
            {{"flag": "-a", "meaning": "show all files"}}
        ],
        "valid": true,
        "is_dangerous": false
    }}

    User: "delete this entire folder recursively"
    JSON Output:
    {{
        "command": "rm -rf .",
        "explanation": "Forcefully deletes everything in the current directory.",
        "parameters": [
            {{"flag": "-r", "meaning": "recursive"}},
            {{"flag": "-f", "meaning": "force"}}
        ],
        "valid": true,
        "is_dangerous": true
    }}

    User: "make me a sandwich"
    JSON Output:
    {{
        "command": "",
        "explanation": "I am a Linux tool. Please ask about terminal commands.",
        "parameters": [],
        "valid": false,
        "is_dangerous": false
    }}

    ### END EXAMPLES ###

    Return ONLY the raw JSON object. No markdown formatting.
    """

    # 3. Build the Message Chain
    # We append the new user question to the history
    conversation_history.append({'role': 'user', 'content': user_question})
    
    # We send the System Prompt (Instructions) + The Full Conversation History
    messages = [{'role': 'system', 'content': system_prompt}] + conversation_history

    try:
        # 4. Call the AI
        response = ollama.chat(model='phi3', messages=messages, format='json')
        content = response['message']['content']
        
        # 5. Save the AI's answer to history (so it remembers context next time)
        conversation_history.append({'role': 'assistant', 'content': content})
        
        return json.loads(content)
        
    except Exception as e:
        # Fallback if the AI gives bad JSON or crashes
        return {
            "valid": False,
            "command": "",
            "explanation": f"Brain Error: {str(e)}",
            "parameters": [],
            "is_dangerous": False
        }
