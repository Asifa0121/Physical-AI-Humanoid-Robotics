# Data Model for Book Specification

## Entities

### Book
*   **Description**: Represents the entire textbook, comprising multiple parts and chapters.
*   **Fields**:
    *   `id`: Unique identifier (UUID)
    *   `title`: The title of the book (string)
    *   `author`: The author(s) of the book (string, e.g., "AI Agents")
    *   `description`: A brief summary of the book (string)
    *   `published_date`: Date of publication (date)
    *   `version`: Current version of the book content (string, e.g., "1.0.0")
*   **Relationships**: Has many `Part`s.

### Part
*   **Description**: A major section or part of the book.
*   **Fields**:
    *   `id`: Unique identifier (UUID)
    *   `book_id`: Foreign key to `Book` (UUID)
    *   `title`: Title of the part (string)
    *   `order`: Display order within the book (integer)
*   **Relationships**: Belongs to one `Book`, has many `Chapter`s.

### Chapter
*   **Description**: A single chapter of the book, containing educational content.
*   **Fields**:
    *   `id`: Unique identifier (UUID)
    *   `part_id`: Foreign key to `Part` (UUID)
    *   `title`: Title of the chapter (string)
    *   `content`: Markdown content of the chapter (text)
    *   `order`: Display order within its part (integer)
    *   `version`: Version of the chapter content (string)
    *   `difficulty_level`: Estimated difficulty (string, e.g., "beginner", "intermediate", "advanced")
*   **Relationships**: Belongs to one `Part`.

### User
*   **Description**: A reader of the book who can sign up and personalize their experience.
*   **Fields**:
    *   `id`: Unique identifier (UUID)
    *   `email`: User's email address (string, unique)
    *   `password_hash`: Hashed password (string)
    *   `created_at`: Timestamp of user creation (datetime)
    *   `last_login`: Timestamp of last login (datetime)
*   **Relationships**: Has one `Profile`.

### Profile
*   **Description**: Stores personalization settings and user-specific information.
*   **Fields**:
    *   `id`: Unique identifier (UUID)
    *   `user_id`: Foreign key to `User` (UUID, unique)
    *   `skill_level`: User's self-declared skill level (string, e.g., "novice", "experienced")
    *   `hardware_setup`: Description of user's hardware (string, e.g., "Jetson Nano", "NVIDIA AGX Xavier", "None")
    *   `ros_experience`: User's ROS experience (boolean)
    *   `has_jetson`: Indicates if user has a Jetson device (boolean)
*   **Relationships**: Belongs to one `User`.

### Question
*   **Description**: A question asked by a user to the RAG chatbot.
*   **Fields**:
    *   `id`: Unique identifier (UUID)
    *   `user_id`: Foreign key to `User` (UUID, optional)
    *   `session_id`: Identifier for the chatbot conversation session (UUID)
    *   `text`: The actual question text (string)
    *   `context`: Text provided by the user (e.g., highlighted text) or generated from chat history (text, optional)
    *   `timestamp`: Time when the question was asked (datetime)
*   **Relationships**: Belongs to one `User` (optional).

### Answer
*   **Description**: An answer provided by the RAG chatbot in response to a `Question`.
*   **Fields**:
    *   `id`: Unique identifier (UUID)
    *   `question_id`: Foreign key to `Question` (UUID, unique)
    *   `text`: The answer text (string)
    *   `source_references`: List of references (e.g., chapter IDs, page numbers) (array of strings)
    *   `timestamp`: Time when the answer was generated (datetime)
    *   `is_highlighted_context_answer`: Boolean indicating if the answer was derived solely from highlighted text (boolean)
*   **Relationships**: Belongs to one `Question`.
