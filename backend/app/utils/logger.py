import logging
from datetime import datetime
import json
from typing import Dict, Any, Optional

# Create a custom logger
logger = logging.getLogger("chatbot")
logger.setLevel(logging.DEBUG)

# Create handlers
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)

# Create formatters and add to handlers
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
console_handler.setFormatter(formatter)

# Add handlers to the logger
logger.addHandler(console_handler)


def log_chat_interaction(
    user_id: str,
    message: str,
    response: str,
    conversation_id: Optional[str] = None,
    metadata: Optional[Dict[str, Any]] = None
):
    """
    Log chat interactions for monitoring and debugging
    """
    log_data = {
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": user_id,
        "conversation_id": conversation_id,
        "input": message,
        "output": response,
        "metadata": metadata or {}
    }

    logger.info(f"Chat interaction: {json.dumps(log_data)}")


def log_error(
    error: Exception,
    context: Optional[Dict[str, Any]] = None,
    user_id: Optional[str] = None
):
    """
    Log errors with context for debugging
    """
    error_data = {
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": user_id,
        "error_type": type(error).__name__,
        "error_message": str(error),
        "context": context or {}
    }

    logger.error(f"Error occurred: {json.dumps(error_data)}")


def log_tool_execution(
    tool_name: str,
    user_id: str,
    parameters: Dict[str, Any],
    result: Dict[str, Any],
    success: bool
):
    """
    Log tool executions for monitoring
    """
    log_data = {
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": user_id,
        "tool_name": tool_name,
        "parameters": parameters,
        "result": result,
        "success": success
    }

    logger.info(f"Tool execution: {json.dumps(log_data)}")