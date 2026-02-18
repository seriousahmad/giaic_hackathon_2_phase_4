import json
import uuid
from typing import Dict, Any, Optional
from datetime import datetime


def sanitize_json_response(response_str: str) -> Optional[Dict[Any, Any]]:
    """
    Sanitize and parse JSON response from AI models
    """
    try:
        # Try to extract JSON from code blocks if present
        if "```json" in response_str:
            start_idx = response_str.find("```json") + len("```json")
            end_idx = response_str.find("```", start_idx)
            if end_idx == -1:  # If no closing ```
                end_idx = len(response_str)
            json_str = response_str[start_idx:end_idx].strip()
        elif response_str.strip().startswith("{") or response_str.strip().startswith("["):
            json_str = response_str.strip()
        else:
            # Look for JSON-like structure within the response
            start_idx = response_str.find("{")
            end_idx = response_str.rfind("}") + 1
            if start_idx != -1 and end_idx != 0:
                json_str = response_str[start_idx:end_idx]
            else:
                return None

        return json.loads(json_str)
    except json.JSONDecodeError:
        # Try to fix common JSON issues
        try:
            # Replace single quotes with double quotes (carefully)
            # This is risky but sometimes needed for AI responses
            fixed_str = json_fix_quotes(json_str)
            return json.loads(fixed_str)
        except:
            return None


def json_fix_quotes(text: str) -> str:
    """
    Attempt to fix common quote issues in JSON
    """
    # This is a simplified fix - in practice, you'd want more robust parsing
    # Only replace quotes that look like they're around keys or string values
    import re

    # Fix single quotes around keys
    text = re.sub(r"'(\w+)' *:", r'"\1":', text)
    # Fix single quotes around values
    text = re.sub(r": *'([^']*)'", r': "\1"', text)

    return text


def generate_conversation_id() -> str:
    """
    Generate a unique conversation ID
    """
    return str(uuid.uuid4())


def log_chat_interaction(user_id: str, message: str, response: str, conversation_id: str = None):
    """
    Log chat interaction for monitoring and debugging
    """
    log_data = {
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": user_id,
        "conversation_id": conversation_id or "new",
        "input": message,
        "output": response
    }

    # In a real implementation, this would log to a proper logging system
    print(f"Chat Interaction: {json.dumps(log_data)}")


def format_tool_response(success: bool, data: Dict[str, Any] = None, message: str = "") -> Dict[str, Any]:
    """
    Standardized format for tool responses
    """
    response = {
        "success": success,
        "timestamp": datetime.utcnow().isoformat()
    }

    if data:
        response["data"] = data
    if message:
        response["message"] = message

    return response