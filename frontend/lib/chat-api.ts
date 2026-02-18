import { httpApiService } from './httpApiService';

// Types for the chat API
export interface ChatRequest {
  message: string;
  conversation_id?: string;
}

export interface ToolCall {
  name: string;
  parameters: Record<string, any>;
  result?: any;
}

export interface ChatResponse {
  response: string;
  conversation_id: string;
  tool_calls: ToolCall[];
  error?: string;
}

export interface Message {
  id: string;
  role: 'user' | 'assistant' | 'system' | 'tool';
  content: string;
  timestamp: string;
  toolCalls?: ToolCall[];
}

// Hook to handle chat API calls
export const useChatApi = () => {
  const sendMessage = async (userId: string, data: ChatRequest): Promise<ChatResponse> => {
    try {
      // The httpApiService doesn't have a generic post method, we need to make the fetch call directly
      const token = localStorage.getItem('access_token');

      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/${userId}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify(data)
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
      }

      const responseData = await response.json();

      // The chat endpoint returns ChatResponse directly, not wrapped in success/data
      // Check if it has the expected ChatResponse fields
      if (!responseData.response || typeof responseData.response !== 'string') {
        throw new Error(responseData.error || 'Failed to send message - invalid response format');
      }

      // Return the response data as is, but ensure success format for consistency
      return {
        ...responseData,
        success: true
      };
    } catch (error) {
      console.error('Error sending message:', error);
      throw error;
    }
  };

  return {
    sendMessage
  };
};

// Direct API functions for chat operations
export const chatApi = {
  sendMessage: async (userId: string, data: ChatRequest): Promise<ChatResponse> => {
    const token = localStorage.getItem('access_token');

    const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/${userId}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify(data)
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    }

    const responseData = await response.json();

    // The chat endpoint returns ChatResponse directly, not wrapped in success/data
    // Check if it has the expected ChatResponse fields
    if (!responseData.response || typeof responseData.response !== 'string') {
      throw new Error(responseData.error || 'Failed to send message - invalid response format');
    }

    // Return the response data as is, but ensure success format for consistency
    return {
      ...responseData,
      success: true
    };
  }
};