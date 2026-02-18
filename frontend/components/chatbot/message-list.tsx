import { Message } from '../../lib/chat-api';

interface MessageListProps {
  messages: Message[];
}

export const MessageList = ({ messages }: MessageListProps) => {
  return (
    <div className="space-y-4">
      {messages.length === 0 ? (
        <div className="text-center text-gray-500 dark:text-gray-400 py-8">
          <p>Start a conversation by sending a message!</p>
          <p className="text-sm mt-2">Try asking me to add, list, or update your tasks.</p>
        </div>
      ) : (
        messages.map((message) => (
          <div
            key={message.id}
            className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div
              className={`max-w-[80%] rounded-lg px-4 py-2 ${
                message.role === 'user'
                  ? 'bg-blue-500 text-white'
                  : 'bg-gray-200 dark:bg-gray-700 text-gray-800 dark:text-gray-200'
              }`}
            >
              <div className="whitespace-pre-wrap">{message.content}</div>

              {message.toolCalls && message.toolCalls.length > 0 && (
                <div className="mt-2 pt-2 border-t border-gray-300 dark:border-gray-600 text-xs opacity-75">
                  <details>
                    <summary>Tool calls executed:</summary>
                    <div className="mt-1 space-y-1">
                      {message.toolCalls.map((toolCall, index) => (
                        <div key={index} className="font-mono text-xs bg-black bg-opacity-10 dark:bg-opacity-20 p-2 rounded">
                          <div className="font-semibold">{toolCall.name}</div>
                          <div>Params: {JSON.stringify(toolCall.parameters)}</div>
                          {toolCall.result && (
                            <div>Result: {typeof toolCall.result === 'string' ? toolCall.result : JSON.stringify(toolCall.result)}</div>
                          )}
                        </div>
                      ))}
                    </div>
                  </details>
                </div>
              )}

              {message.timestamp && (
                <div className="text-xs opacity-70 mt-1">
                  {new Date(message.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                </div>
              )}
            </div>
          </div>
        ))
      )}
    </div>
  );
};