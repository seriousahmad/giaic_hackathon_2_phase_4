import cohere
from typing import Dict, Any, List, Optional
import asyncio
import logging
import time
from ..core.config import COHERE_API_KEY, COHERE_MODEL_NAME

logger = logging.getLogger(__name__)

class CohereClient:
    """Wrapper for Cohere API interactions"""

    def __init__(self):
        self._client = None
        self._initialized = False
        self.model_name = COHERE_MODEL_NAME
        self.max_retries = 3
        self.retry_delay = 1  # seconds

    @property
    def client(self):
        """Lazy initialization of the Cohere client"""
        if not self._initialized:
            if not COHERE_API_KEY:
                raise ValueError("COHERE_API_KEY environment variable is not set")

            self._client = cohere.AsyncClient(api_key=COHERE_API_KEY)
            self._initialized = True

        return self._client

    async def chat(
        self,
        message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        tools: Optional[List[Dict[str, Any]]] = None,
        tool_results: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, Any]:
        """
        Perform a chat completion with Cohere with retry logic

        Args:
            message: The user's message
            conversation_history: List of previous messages
            tools: List of available tools in JSON format
            tool_results: Results from previously executed tools

        Returns:
            Response from Cohere API
        """
        last_exception = None

        for attempt in range(self.max_retries):
            try:
                # Prepare the chat request
                chat_kwargs = {
                    "model": self.model_name,
                    "message": message,
                    "temperature": 0.7
                }

                # Include conversation history if available
                if conversation_history:
                    chat_kwargs["chat_history"] = conversation_history

                # Include tools if provided
                if tools:
                    chat_kwargs["tools"] = tools

                # Include tool results if available
                if tool_results:
                    chat_kwargs["tool_results"] = tool_results
                    # When tool results are provided, force the model to use them
                    chat_kwargs["force_single_step"] = True

                # Make the API call - this will trigger client initialization if needed
                response = await self.client.chat(**chat_kwargs)

                # Return the structured response
                result = {
                    "text": response.text,
                    "finish_reason": response.finish_reason,
                    "tool_calls": []
                }

                # Extract tool calls if present
                if hasattr(response, 'tool_calls') and response.tool_calls:
                    result["tool_calls"] = [
                        {
                            "name": tool_call.name,
                            "parameters": tool_call.parameters
                        }
                        for tool_call in response.tool_calls
                    ]

                return result

            except ValueError as e:
                # Handle ValueError specifically (like missing API key) - don't retry
                if "COHERE_API_KEY" in str(e):
                    logger.error(f"Configuration error: {str(e)}")
                    raise  # Re-raise configuration errors immediately
                else:
                    # Some other ValueError, treat as API error
                    last_exception = e
                    logger.error(f"ValueError in Cohere API call: {str(e)}")
                    break  # Don't retry for ValueErrors that aren't API key related
            except Exception as e:
                last_exception = e
                logger.warning(f"Cohere API attempt {attempt + 1} failed: {str(e)}")

                if attempt < self.max_retries - 1:  # Don't sleep after the last attempt
                    await asyncio.sleep(self.retry_delay * (2 ** attempt))  # Exponential backoff
                else:
                    logger.error(f"All {self.max_retries} attempts to call Cohere API failed: {str(e)}")

        # If all retries fail, return a fallback response
        logger.error(f"Cohere API failed after {self.max_retries} attempts. Returning fallback response.")
        return {
            "text": "I'm sorry, but I'm currently experiencing difficulties processing your request. Please try again in a moment.",
            "finish_reason": "error",
            "tool_calls": [],
            "error": str(last_exception) if last_exception else "Unknown error after retries"
        }

    async def embed(self, texts: List[str]) -> List[float]:
        """Generate embeddings for the given texts with retry logic"""
        for attempt in range(self.max_retries):
            try:
                response = await self.client.embed(
                    texts=texts,
                    model=self.model_name
                )
                return response.embeddings
            except ValueError as e:
                # Handle ValueError specifically (like missing API key) - don't retry
                if "COHERE_API_KEY" in str(e):
                    logger.error(f"Configuration error in embed: {str(e)}")
                    raise  # Re-raise configuration errors immediately
                else:
                    # Some other ValueError, treat as API error
                    logger.error(f"ValueError in Cohere embed: {str(e)}")
                    raise  # Don't retry for ValueErrors that aren't API key related
            except Exception as e:
                logger.warning(f"Cohere embed attempt {attempt + 1} failed: {str(e)}")

                if attempt < self.max_retries - 1:
                    await asyncio.sleep(self.retry_delay * (2 ** attempt))
                else:
                    logger.error(f"All {self.max_retries} embed attempts failed: {str(e)}")
                    raise  # Re-raise the last exception after all retries

        # This line should not be reached, but included for completeness
        raise Exception("Embedding failed after all attempts")

# Global instance
cohere_client = CohereClient()