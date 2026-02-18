import os
from dotenv import load_dotenv

load_dotenv()

# Cohere Configuration
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
COHERE_MODEL_NAME = os.getenv("COHERE_MODEL_NAME", "command-a-03-2025")  # Using the correct model from Cohere

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_test.db")

# JWT Configuration
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "zaEq9RFQOTCi0mvjwm279H9vYUWWfbDH")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
JWT_ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

# Application Configuration
DEBUG = os.getenv("DEBUG", "False").lower() == "true"