import json
import re
from typing import Dict, Any, Optional, List
from ..utils.ai_utils import sanitize_json_response


def extract_tool_calls_from_response(response_text: str) -> List[Dict[str, Any]]:
    """
    Extract tool calls from AI response text.

    Args:
        response_text: Raw response from the AI model

    Returns:
        List of tool call dictionaries
    """
    # First try to parse as JSON directly
    parsed_json = sanitize_json_response(response_text)
    if parsed_json:
        # Check if this is a single tool call or multiple
        if isinstance(parsed_json, dict):
            if 'name' in parsed_json or 'function' in parsed_json:
                return [parsed_json]
        elif isinstance(parsed_json, list):
            return parsed_json

    # If direct parsing doesn't work, look for JSON within code blocks
    tool_calls = []

    # Look for JSON within ```json code blocks
    json_blocks = re.findall(r'```json\s*\n({.*?})\n```', response_text, re.DOTALL)
    for block in json_blocks:
        try:
            parsed_block = json.loads(block)
            if isinstance(parsed_block, dict) and 'name' in parsed_block:
                tool_calls.append(parsed_block)
            elif isinstance(parsed_block, list):
                tool_calls.extend(parsed_block)
        except json.JSONDecodeError:
            continue

    # Look for individual JSON objects
    json_objects = re.findall(r'{[^{}]*(?:{[^{}]*}[^{}]*)*}', response_text)
    for obj_str in json_objects:
        try:
            obj = json.loads(obj_str)
            if isinstance(obj, dict) and 'name' in obj:
                tool_calls.append(obj)
        except json.JSONDecodeError:
            continue

    return tool_calls


def validate_tool_call(tool_call: Dict[str, Any]) -> bool:
    """
    Validate a tool call dictionary.

    Args:
        tool_call: Dictionary representing a tool call

    Returns:
        True if valid, False otherwise
    """
    if not isinstance(tool_call, dict):
        return False

    # Check if it has required fields for Cohere tool calling format
    if 'name' in tool_call and 'parameters' in tool_call:
        return True

    # Check alternative formats
    if 'function' in tool_call and isinstance(tool_call['function'], dict):
        if 'name' in tool_call['function']:
            return True

    return False


def format_tool_call_for_execution(tool_call: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Format a tool call for execution by the backend tools.

    Args:
        tool_call: Raw tool call from AI response

    Returns:
        Formatted tool call or None if invalid
    """
    if not validate_tool_call(tool_call):
        return None

    # Handle Cohere-style tool call
    if 'name' in tool_call and 'parameters' in tool_call:
        return {
            'name': tool_call['name'],
            'arguments': tool_call['parameters']
        }

    # Handle OpenAI-style tool call (for compatibility)
    if 'function' in tool_call and isinstance(tool_call['function'], dict):
        function_name = tool_call['function'].get('name')
        arguments_str = tool_call['function'].get('arguments', '{}')

        try:
            if isinstance(arguments_str, str):
                arguments = json.loads(arguments_str)
            else:
                arguments = arguments_str
        except json.JSONDecodeError:
            arguments = {}

        return {
            'name': function_name,
            'arguments': arguments
        }

    return None


def parse_tool_response(response: Dict[str, Any]) -> str:
    """
    Format a tool response for the AI model.

    Args:
        response: Response from a backend tool

    Returns:
        Formatted string for AI model
    """
    if response.get('success'):
        if 'data' in response:
            return f"Tool executed successfully. Result: {json.dumps(response['data'])}"
        elif 'message' in response:
            return f"Tool executed successfully. {response['message']}"
        else:
            return "Tool executed successfully."
    else:
        error_msg = response.get('error', response.get('message', 'Unknown error'))
        return f"Tool execution failed: {error_msg}"


def prepare_tool_results(tool_responses: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Prepare tool results in the format expected by Cohere.

    Args:
        tool_responses: List of responses from backend tools

    Returns:
        Formatted list of tool results for Cohere
    """
    results = []
    for response in tool_responses:
        # Convert to Cohere format
        result = {
            "call": {
                "name": response.get("tool_name", "unknown"),
                "parameters": response.get("arguments", {})
            },
            "outputs": [{
                "success": response.get("success", True),
                "result": parse_tool_response(response)
            }]
        }
        results.append(result)

    return results