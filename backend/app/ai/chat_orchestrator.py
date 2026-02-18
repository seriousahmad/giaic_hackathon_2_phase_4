import asyncio
import logging
from typing import Dict, Any, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession

from .cohere_client import cohere_client
from .tool_parser import extract_tool_calls_from_response, format_tool_call_for_execution, prepare_tool_results
from ..tools.todo_tools import get_tool_by_name, ALL_TOOLS
from ..database.session import get_session
from ..utils.ai_utils import log_chat_interaction
from .prompts import SYSTEM_PROMPT

logger = logging.getLogger(__name__)


class ChatOrchestrator:
    """Manages the complete AI chat orchestration loop"""

    def __init__(self):
        self.max_iterations = 5  # Prevent infinite loops
        self.coherence_client = cohere_client

    async def process_chat_request(
        self,
        user_id: str,
        message: str,
        db_session: AsyncSession,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        """
        Main orchestration loop: processes user input and manages AI interactions

        Args:
            user_id: ID of the authenticated user
            message: User's input message
            db_session: Database session for tool execution
            conversation_history: Previous conversation messages

        Returns:
            Dictionary with AI response and any tool calls made
        """
        try:
            iteration = 0
            current_message = message
            all_tool_calls = []
            tool_results = []

            # Prepare available tools in Cohere format
            available_tools = [tool.get_schema() for tool in ALL_TOOLS]

            # Initial call to Cohere with tools
            try:
                response = await self.coherence_client.chat(
                    message=current_message,
                    conversation_history=conversation_history,
                    tools=available_tools
                )
            except ValueError as e:
                # Handle configuration errors like missing API key
                if "COHERE_API_KEY" in str(e):
                    logger.error(f"Configuration error: {str(e)}")
                    return {
                        "response": "AI service is not properly configured. Please contact the administrator.",
                        "tool_calls": [],
                        "success": False,
                        "error": str(e)
                    }
                else:
                    # Re-raise other ValueErrors
                    raise

            # Check if the response indicates an error occurred after retries
            if response.get('error'):
                logger.error(f"Cohere client returned error: {response['error']}")
                return {
                    "response": "I'm sorry, but I'm currently experiencing technical difficulties. Please try again later.",
                    "tool_calls": [],
                    "success": False,
                    "error": response.get('error')
                }

            # Process any tool calls returned by Cohere
            while response.get('tool_calls') and iteration < self.max_iterations:
                iteration += 1

                # Execute each tool call
                for tool_call in response.get('tool_calls', []):
                    # Log the tool call
                    logger.info(f"Executing tool: {tool_call}")

                    # Execute the tool and collect result
                    tool_result = await self.execute_tool(
                        tool_call=tool_call,
                        user_id=user_id,
                        db_session=db_session
                    )

                    all_tool_calls.append(tool_call)
                    tool_results.append(tool_result)

                    # If execution failed, we might want to stop
                    if not tool_result.get('success'):
                        logger.warning(f"Tool execution failed: {tool_result}")
                        break

                # If there were errors, break the loop to return an error message
                if tool_results and not all(tr.get('success') for tr in tool_results[-len(response.get('tool_calls', [])):]):
                    break

                # Prepare next call with tool results
                try:
                    response = await self.coherence_client.chat(
                        message=current_message,  # Original message
                        conversation_history=conversation_history,
                        tools=available_tools,
                        tool_results=prepare_tool_results(tool_results)
                    )
                except ValueError as e:
                    # Handle configuration errors like missing API key
                    if "COHERE_API_KEY" in str(e):
                        logger.error(f"Configuration error: {str(e)}")
                        return {
                            "response": "AI service is not properly configured. Please contact the administrator.",
                            "tool_calls": all_tool_calls,
                            "success": False,
                            "error": str(e)
                        }
                    else:
                        # Re-raise other ValueErrors
                        raise

                # Check if the subsequent response also indicates an error
                if response.get('error'):
                    logger.error(f"Cohere client returned error: {response['error']}")
                    return {
                        "response": "I'm sorry, but I'm currently experiencing technical difficulties. Please try again later.",
                        "tool_calls": all_tool_calls,
                        "success": False,
                        "error": response.get('error')
                    }

            # Prepare the final response
            final_response = {
                "response": response.get('text', "I processed your request."),
                "tool_calls": all_tool_calls,
                "success": True
            }

            # Log the interaction
            log_chat_interaction(
                user_id=user_id,
                message=message,
                response=final_response["response"],
                conversation_history=conversation_history
            )

            return final_response

        except Exception as e:
            logger.error(f"Error in process_chat_request: {str(e)}")
            return {
                "response": "I encountered an unexpected error while processing your request. Please try again later.",
                "tool_calls": [],
                "success": False,
                "error": str(e)
            }

    async def execute_tool(
        self,
        tool_call: Dict[str, Any],
        user_id: str,
        db_session: AsyncSession
    ) -> Dict[str, Any]:
        """
        Execute a single tool call with user isolation

        Args:
            tool_call: Dictionary with tool name and parameters
            user_id: ID of the authenticated user
            db_session: Database session for the tool operation

        Returns:
            Result of tool execution
        """
        tool_name = tool_call.get('name') or (tool_call.get('function', {}) or {}).get('name')

        if not tool_name:
            return {
                "success": False,
                "error": "No tool name specified",
                "message": "No tool name specified"
            }

        # Get the tool by name
        tool = get_tool_by_name(tool_name)
        if not tool:
            return {
                "success": False,
                "error": f"Unknown tool: {tool_name}",
                "message": f"Unknown tool: {tool_name}"
            }

        # Extract parameters from the tool call
        arguments = tool_call.get('parameters') or tool_call.get('function', {}).get('parameters', {})

        # Execute the tool
        try:
            # Pass the db session as a parameter to the tool
            result = await tool.execute(
                user_id=user_id,
                db=db_session,
                **arguments
            )
            return result
        except Exception as e:
            logger.error(f"Error executing tool {tool_name}: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "message": f"Error executing tool: {str(e)}"
            }

    async def simple_process_request(
        self,
        user_id: str,
        message: str,
        db_session: AsyncSession
    ) -> Dict[str, Any]:
        """
        Simplified orchestration without conversation history

        Args:
            user_id: ID of the authenticated user
            message: User's input message
            db_session: Database session for tool execution

        Returns:
            Dictionary with AI response
        """
        try:
            # Just call Cohere directly without tools initially
            try:
                response = await self.coherence_client.chat(
                    message=message,
                    tools=[tool.get_schema() for tool in ALL_TOOLS]
                )
            except ValueError as e:
                # Handle configuration errors like missing API key
                if "COHERE_API_KEY" in str(e):
                    logger.error(f"Configuration error: {str(e)}")
                    return {
                        "response": "AI service is not properly configured. Please contact the administrator.",
                        "tool_calls": [],
                        "success": False,
                        "error": str(e)
                    }
                else:
                    # Re-raise other ValueErrors
                    raise

            # Check if the response indicates an error occurred after retries
            if response.get('error'):
                logger.error(f"Cohere client returned error: {response['error']}")
                return {
                    "response": "I'm sorry, but I'm currently experiencing technical difficulties. Please try again later.",
                    "tool_calls": [],
                    "success": False,
                    "error": response.get('error')
                }

            # If there are tool calls, execute them
            if response.get('tool_calls'):
                tool_results = []
                all_tool_calls = []

                for tool_call in response.get('tool_calls', []):
                    tool_result = await self.execute_tool(
                        tool_call=tool_call,
                        user_id=user_id,
                        db_session=db_session
                    )

                    all_tool_calls.append(tool_call)
                    tool_results.append(tool_result)

                # If tools were executed, get final response with tool results
                if tool_results:
                    try:
                        final_response = await self.coherence_client.chat(
                            message=message,
                            tools=[tool.get_schema() for tool in ALL_TOOLS],
                            tool_results=prepare_tool_results(tool_results)
                        )
                    except ValueError as e:
                        # Handle configuration errors like missing API key
                        if "COHERE_API_KEY" in str(e):
                            logger.error(f"Configuration error: {str(e)}")
                            return {
                                "response": "AI service is not properly configured. Please contact the administrator.",
                                "tool_calls": all_tool_calls,
                                "tool_results": tool_results,
                                "success": False,
                                "error": str(e)
                            }
                        else:
                            # Re-raise other ValueErrors
                            raise

                    # Check if the final response also indicates an error
                    if final_response.get('error'):
                        return {
                            "response": "I'm sorry, but I'm currently experiencing technical difficulties. Please try again later.",
                            "tool_calls": all_tool_calls,
                            "tool_results": tool_results,
                            "success": False,
                            "error": final_response.get('error')
                        }

                    return {
                        "response": final_response.get('text', response.get('text', "Processed your request.")),
                        "tool_calls": all_tool_calls,
                        "tool_results": tool_results,
                        "success": True
                    }

            return {
                "response": response.get('text', "Processed your request."),
                "tool_calls": [],
                "success": True
            }
        except Exception as e:
            logger.error(f"Error in simple_process_request: {str(e)}")
            return {
                "response": "I encountered an unexpected error while processing your request. Please try again later.",
                "tool_calls": [],
                "success": False,
                "error": str(e)
            }


# Global instance
chat_orchestrator = ChatOrchestrator()