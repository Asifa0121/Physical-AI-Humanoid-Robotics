# Quickstart Guide: Physical AI & Humanoid Robotics Book Project

This guide provides a high-level overview to get the Physical AI & Humanoid Robotics Book project up and running.

## 1. Project Overview

The project consists of:
*   **Frontend**: A Docusaurus v3 application for serving the textbook content.
*   **Backend**: A FastAPI application providing API services for the RAG chatbot, user authentication, personalization, and Urdu translation.
*   **AI Agents**: Python-based agents responsible for generating book content.
*   **Database**: Neon Postgres for user profiles and personalization settings.
*   **Vector Database**: Qdrant for storing and querying vector embeddings for the RAG chatbot.

## 2. Prerequisites

Before you begin, ensure you have the following installed:
*   Git
*   Python 3.11+
*   Node.js (LTS version)
*   Docker (for local development of Qdrant/Postgres, if not using cloud services)
*   Access to a Neon Postgres database instance (or local setup)
*   Access to a Qdrant Cloud instance (or local setup)
*   OpenAI API key (or similar for ChatKit/Agents)

## 3. Setup Steps

### 3.1. Clone the Repository

```bash
git clone [repository_url]
cd physical-ai-robotics-book
```

### 3.2. Backend Setup

Navigate to the `backend/` directory.

#### 3.2.1. Virtual Environment & Dependencies

```bash
cd backend
python -m venv venv
./venv/Scripts/activate # On Windows
source venv/bin/activate # On Linux/macOS
pip install -r requirements.txt # (assuming requirements.txt exists)
```

#### 3.2.2. Environment Variables

Create a `.env` file in the `backend/` directory with the following (example) variables:

```
DATABASE_URL="postgresql://user:password@host:port/database"
QDRANT_URL="https://[cluster-url].qdrant.tech"
QDRANT_API_KEY="your_qdrant_api_key"
OPENAI_API_KEY="your_openai_api_key"
```
*Note: Replace placeholders with your actual Neon Postgres and Qdrant credentials, and OpenAI API key.*

#### 3.2.3. Run the Backend

```bash
uvicorn main:app --reload
```
The backend API will typically be available at `http://localhost:8000`.

### 3.3. Frontend Setup (Docusaurus)

Navigate to the `frontend/docusaurus-project/` directory.

#### 3.3.1. Install Dependencies

```bash
cd frontend/docusaurus-project
npm install
```

#### 3.3.2. Run the Frontend

```bash
npm start
```
The Docusaurus site will typically be available at `http://localhost:3000`.

## 4. AI Agents

The AI agents responsible for content generation reside in `backend/src/agents/`. Their execution is typically orchestrated via specific scripts or a CI/CD pipeline (e.g., GitHub Actions) and will populate the markdown files in `frontend/docusaurus-project/src/data/` (or similar content directory).

## 5. Next Steps

*   Explore the Docusaurus site in your browser.
*   Interact with the RAG chatbot via the frontend UI.
*   Test user signup, login, and personalization features.
*   Review generated book content and contribute to its refinement.
