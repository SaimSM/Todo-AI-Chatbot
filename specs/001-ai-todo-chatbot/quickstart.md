# Quickstart Guide: AI-Powered Todo Chatbot

This guide provides instructions to quickly set up and run the AI-Powered Todo Chatbot.

## Prerequisites

-   Python 3.9+
-   Docker (for Neon PostgreSQL database)
-   `pip` for Python package management
-   `npm` or `yarn` for Frontend (OpenAI ChatKit) dependencies

## Setup Backend

1.  **Clone the repository:**
    ```bash
    git clone [REPOSITORY_URL]
    cd [REPOSITORY_NAME]/backend
    ```
2.  **Set up virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    ./venv/Scripts/activate # On Windows
    source venv/bin/activate # On macOS/Linux
    pip install -r requirements.txt
    ```
3.  **Configure environment variables:**
    Create a `.env` file in the `backend/` directory with the following variables:
    ```
    DATABASE_URL="postgresql+asyncpg://user:pass@host:port/db"
    OPENAI_API_KEY="your_openai_api_key"
    JWT_SECRET_KEY="your_jwt_secret_key"
    ```
    *   `DATABASE_URL`: Connection string for your Neon PostgreSQL database.
    *   `OPENAI_API_KEY`: Your OpenAI API key for AI agent integration.
    *   `JWT_SECRET_KEY`: A strong secret key for JWT token encryption.
4.  **Initialize Alembic for migrations:**
    ```bash
    alembic init -t async backend/alembic
    # Edit backend/alembic.ini to point to your database.py metadata
    ```
5.  **Run database migrations (SQLModel):**
    ```bash
    alembic revision --autogenerate -m "Initial migration"
    alembic upgrade head
    ```
6.  **Start the FastAPI server:**
    ```bash
    uvicorn main:app --reload
    ```
    The backend API will be available at `http://127.0.0.1:8000`.

## Setup Frontend (OpenAI ChatKit)

1.  **Navigate to the frontend directory:**
    ```bash
    cd ../frontend
    ```
2.  **Install dependencies:**
    ```bash
    npm install # or yarn install
    ```
3.  **Configure environment variables:**
    Create a `.env` file in the `frontend/` directory if required by ChatKit, pointing to your backend API.
    ```
    REACT_APP_API_URL="http://127.0.0.1:8000/api"
    ```
4.  **Start the frontend development server:**
    ```bash
    npm start # or yarn start
    ```
    The frontend application will typically open in your browser at `http://localhost:3000`.

## Interacting with the Chatbot

1.  **Register a User (Example):**
    Use a tool like `curl` or Postman to register a user via your authentication API (if not handled by frontend).
2.  **Obtain a JWT Token:**
    Log in with the registered user to obtain a JWT token. This token will be used for authenticated requests.
3.  **Chat via API (Example `curl`):**
    ```bash
    curl -X POST "http://127.0.0.1:8000/api/your_user_id/chat" \
         -H "Authorization: Bearer YOUR_JWT_TOKEN" \
         -H "Content-Type: application/json" \
         -d '{ 
               "message": "Add a new task: call mom",
               "conversation_id": "optional_existing_conversation_id"
             }'
    ```
    Replace `your_user_id` and `YOUR_JWT_TOKEN` with actual values.

## Key MCP Tools

The AI agent will invoke the following MCP tools for task operations:

-   `add_task(description: str)`
-   `list_tasks()`
-   `update_task(task_id: int, description: str = None, is_complete: bool = None)`
-   `complete_task(task_id: int)`
-   `delete_task(task_id: int)`