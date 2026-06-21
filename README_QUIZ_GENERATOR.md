# Module 2 - Quiz Generator 📝

## Overview
The Quiz Generator is an AI-powered module that generates MCQ (Multiple Choice Questions) quizzes on any topic with configurable difficulty levels. It's part of the AIIMS (AI Internship Management System) project.

## Features
✨ **AI-Powered Quiz Generation** - Uses LLM to generate relevant MCQ questions
📊 **Multiple Difficulty Levels** - Easy, Medium, and Hard quiz options
🎯 **Instant Scoring** - Real-time score calculation and feedback
📚 **Detailed Explanations** - Each answer includes educational explanations
🔧 **Flexible Configuration** - Customize topic, difficulty, and number of questions
🎨 **Modern UI** - Clean, intuitive Streamlit interface

## Project Structure
```
Module 2 - Quiz Generator/
├── quiz_generator_backend.py    # FastAPI backend API endpoints
├── quiz_generator_frontend.py   # Streamlit UI frontend
├── requirements.txt             # Python dependencies
├── README.md                    # This file
└── API_DOCUMENTATION.md         # Detailed API docs
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Create Virtual Environment
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Backend Server
```bash
python quiz_generator_backend.py
```
The backend will start on `http://localhost:8002`

### Step 4: Run Frontend (in a new terminal)
Make sure your virtual environment is activated, then:
```bash
streamlit run quiz_generator_frontend.py
```
The frontend will open at `http://localhost:8501`

## API Endpoints

### 1. Generate Quiz
**Endpoint:** `POST /generate-quiz`

**Request Body:**
```json
{
  "topic": "Python Lists",
  "difficulty": "Medium",
  "num_questions": 5
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Quiz generated successfully with 5 questions",
  "data": {
    "quiz_id": "quiz_1234567890",
    "topic": "Python Lists",
    "difficulty": "Medium",
    "total_questions": 5,
    "questions": [
      {
        "question_id": 1,
        "question_text": "What is the correct way to create a list in Python?",
        "options": [
          {"id": "A", "text": "list = [1, 2, 3]"},
          {"id": "B", "text": "list = (1, 2, 3)"},
          ...
        ],
        "correct_answer": "A",
        "explanation": "In Python, square brackets [] are used to create lists..."
      },
      ...
    ],
    "generated_at": "2024-01-15T10:30:45.123456"
  }
}
```

### 2. Health Check
**Endpoint:** `GET /`

**Response:**
```json
{
  "status": "success",
  "message": "Quiz Generator Module is running",
  "module": "Module 2 - Quiz Generator"
}
```

### 3. Get Available Topics
**Endpoint:** `GET /quiz-topics`

**Response:**
```json
{
  "status": "success",
  "message": "Available topics retrieved",
  "data": {
    "topics": [
      "Python",
      "JavaScript",
      "Data Structures",
      "Web Development",
      "Machine Learning",
      "Database Design"
    ]
  }
}
```

### 4. Evaluate Answers
**Endpoint:** `POST /evaluate-answers`

**Request Body:**
```json
{
  "quiz_id": "quiz_1234567890",
  "answers": {
    "1": "A",
    "2": "B",
    "3": "C"
  }
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Answers evaluated successfully",
  "data": {
    "quiz_id": "quiz_1234567890",
    "score": 85,
    "feedback": "Good job! Review the explanations for incorrect answers."
  }
}
```

## Standard Response Format

All API responses follow this standard format:
```json
{
  "status": "success|error",
  "message": "Human-readable message",
  "data": {
    // Response data (varies by endpoint)
  }
}
```

## Configuration Options

### Difficulty Levels
- **Easy**: Basic questions, simple concepts
- **Medium**: Intermediate questions, practical applications
- **Hard**: Advanced questions, edge cases, optimization

### Question Parameters
- **topic**: Any learning subject (e.g., Python, JavaScript, DSA)
- **num_questions**: 5-10 questions per quiz
- **difficulty**: Easy, Medium, or Hard

## Frontend Features

### Quiz Configuration Panel (Sidebar)
- Topic input field (text or selection)
- Difficulty level radio buttons
- Number of questions slider (5-10)
- Generate Quiz button

### Quiz Display
- Question counter and progress
- Multiple choice options with clear labeling
- Real-time answer tracking
- Submit and regenerate buttons

### Results Dashboard
- Score display (percentage)
- Correct/incorrect count
- Performance rating
- Answer review with explanations

## Backend Architecture

### Core Components

**1. FastAPI Application**
- Handles HTTP requests and responses
- Validates input using Pydantic models
- Manages quiz generation logic

**2. Data Models**
- `QuizRequest`: Input validation for quiz generation
- `QuizQuestion`: Individual question structure
- `QuizResponse`: Complete quiz data structure
- `StandardResponse`: Standard API response format

**3. AI Logic Module**
- `generate_quiz_with_llm()`: Generates quizzes
- Difficulty-based question selection
- Mock implementation (ready for LLM integration)

## Integration with LLMs

The module is designed to work with various LLM providers. To integrate with an actual LLM:

### Option 1: Hugging Face
```python
from huggingface_hub import InferenceClient

def generate_quiz_with_llm(topic, difficulty, num_questions):
    client = InferenceClient(api_key="YOUR_HF_TOKEN")
    prompt = f"Generate {num_questions} {difficulty} MCQ questions on {topic}"
    response = client.text_generation(prompt)
    # Parse and structure the response
    return quiz_data
```

### Option 2: LangChain
```python
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate

def generate_quiz_with_llm(topic, difficulty, num_questions):
    llm = OpenAI(api_key="YOUR_API_KEY")
    prompt = PromptTemplate(...)
    response = llm(prompt.format(topic=topic, difficulty=difficulty))
    return quiz_data
```

### Option 3: OpenAI API
```python
import openai

def generate_quiz_with_llm(topic, difficulty, num_questions):
    openai.api_key = "YOUR_API_KEY"
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": f"Generate {num_questions} {difficulty} questions on {topic}"}]
    )
    return quiz_data
```

## Testing the Module

### Manual Testing Checklist
- [ ] Backend starts without errors
- [ ] Frontend connects to backend successfully
- [ ] Quiz generation works with different topics
- [ ] All difficulty levels produce questions
- [ ] Score calculation is accurate
- [ ] Explanations display correctly
- [ ] UI is responsive and user-friendly

### Testing with cURL
```bash
# Generate a quiz
curl -X POST "http://localhost:8002/generate-quiz" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Python Lists",
    "difficulty": "Medium",
    "num_questions": 5
  }'

# Get available topics
curl -X GET "http://localhost:8002/quiz-topics"

# Health check
curl -X GET "http://localhost:8002/"
```

## Troubleshooting

### Backend Connection Error
**Error:** "Cannot connect to backend at http://localhost:8002"
**Solution:**
1. Ensure FastAPI backend is running: `python quiz_generator_backend.py`
2. Check if port 8002 is not in use
3. Verify firewall settings

### ModuleNotFoundError
**Error:** "No module named 'fastapi'"
**Solution:**
```bash
pip install -r requirements.txt
```

### Streamlit Port Already in Use
**Error:** "Error: Port 8501 is already in use"
**Solution:**
```bash
streamlit run quiz_generator_frontend.py --server.port 8502
```

## Development Roadmap

### Phase 1 ✅
- [x] Basic quiz generation with mock data
- [x] Streamlit UI development
- [x] FastAPI backend setup

### Phase 2 🔄 (Next)
- [ ] Real LLM integration (OpenAI/HuggingFace)
- [ ] Database storage for quiz history
- [ ] User authentication
- [ ] Quiz statistics and analytics

### Phase 3 📋 (Future)
- [ ] Advanced answer evaluation
- [ ] Adaptive difficulty based on performance
- [ ] Quiz sharing and collaboration
- [ ] Export quiz results as PDF

## Code Quality Standards

The module follows these standards:
- **PEP 8**: Python naming and formatting conventions
- **Type Hints**: All functions have type annotations
- **Docstrings**: Comprehensive documentation
- **Error Handling**: Proper exception handling throughout
- **Code Comments**: Clear explanation of complex logic

## Contributing Guidelines

1. **Branch Naming**: `feature/quiz-generator-xxx`
2. **Commit Messages**: Clear, descriptive commit messages
3. **Pull Request**: Include description of changes
4. **Testing**: Test locally before creating PR
5. **Code Review**: Address reviewer feedback promptly

## Performance Considerations

- Quiz generation typically takes 2-5 seconds
- Supports concurrent requests from multiple users
- Caching can be added for frequently requested topics
- Database indexing recommended for production

## Security Considerations

- Input validation on all API endpoints
- Rate limiting recommended for production
- API key management for LLM services
- SQL injection prevention (when DB is added)

## Deployment

### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8002

CMD ["uvicorn", "quiz_generator_backend:app", "--host", "0.0.0.0", "--port", "8002"]
```

### Production Setup
1. Use a production ASGI server (Gunicorn + Uvicorn)
2. Enable CORS for cross-origin requests
3. Set up proper logging and monitoring
4. Configure environment variables for API keys
5. Use a reverse proxy (Nginx/Apache)

## API Documentation

For detailed API documentation, see `API_DOCUMENTATION.md`

## Support & Questions

- **Module Owner**: Nainsee
- **Project Manager**: Engr. Kashif Mujeeb
- **Questions**: Refer to AIIMS documentation or contact module owner

## License

This module is part of the AIIMS internship project. All rights reserved.

---

**Last Updated:** January 2024
**Version:** 1.0.0
**Status:** Active Development
