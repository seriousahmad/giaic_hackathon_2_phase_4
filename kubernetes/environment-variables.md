# Environment Variables Configuration for Kubernetes Deployment

# Database Settings
DATABASE_URL: "postgresql+asyncpg://username:password@neon-db-host:5432/todo_db"
DB_POOL_SIZE: "5"
DB_MAX_OVERFLOW: "10"
DB_POOL_TIMEOUT: "30"
DB_POOL_RECYCLE: "3600"

# Application Settings
SECRET_KEY: "your-super-secret-key-change-in-production"
BETTER_AUTH_SECRET: "your-better-auth-secret-change-in-production"
ENVIRONMENT: "production"

# JWT Settings
JWT_ALGORITHM: "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES: "15"
REFRESH_TOKEN_EXPIRE_DAYS: "7"

# Cohere Settings
COHERE_API_KEY: "your-cohere-api-key"
COHERE_MODEL_NAME: "command-a-03-2025"

# OAuth Settings (if needed)
GOOGLE_CLIENT_ID: ""
GOOGLE_CLIENT_SECRET: ""
GITHUB_CLIENT_ID: ""
GITHUB_CLIENT_SECRET: ""

# CORS Settings
BACKEND_CORS_ORIGINS: "http://localhost:3000,http://localhost:3001"