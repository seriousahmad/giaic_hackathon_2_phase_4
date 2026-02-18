# Quickstart Guide: AI Todo Chatbot

## Prerequisites
- Python 3.12+
- Node.js 18+
- Cohere API key
- Existing Phase II Todo application setup

## Environment Setup
1. Add required environment variables to your `.env` file:
```bash
COHERE_API_KEY=your_cohere_api_key_here
DATABASE_URL=postgresql+asyncpg://...
BETTER_AUTH_SECRET=...
```

2. Install backend dependencies:
```bash
cd backend
pip install cohere-toolkit
```

## Running the Application
1. Start the backend:
```bash
cd backend
uvicorn app.main:app --reload
```

2. Start the frontend:
```bash
cd frontend
npm run dev
```

## Testing the Chatbot
1. Navigate to the dashboard in your browser
2. Locate the chatbot panel (usually in the sidebar or header)
3. Try natural language commands like:
   - "Add a task to buy groceries"
   - "Show my tasks"
   - "Mark task 1 as complete"
   - "Who am I?"

## Key Endpoints
- Backend API: `http://localhost:8000/api/{user_id}/chat`
- Frontend UI: `http://localhost:3000/dashboard`

## Troubleshooting
- **Cohere API errors**: Verify your API key is correct
- **Authentication issues**: Ensure JWT tokens are properly configured
- **Database connection**: Check your DATABASE_URL is correct
- **Conversation not persisting**: Verify database migrations are applied