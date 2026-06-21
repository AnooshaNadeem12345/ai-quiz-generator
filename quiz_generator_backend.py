"""
Module 2 - Quiz Generator Backend
FastAPI endpoint for generating MCQ quizzes with difficulty levels
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
import json
import os
from datetime import datetime

# Initialize FastAPI app
app = FastAPI(
    title="Quiz Generator Module",
    description="AI-powered MCQ quiz generator",
    version="1.0.0"
)

# ==================== MODELS ====================
class QuizRequest(BaseModel):
    """Request model for quiz generation"""
    topic: str = Field(..., min_length=2, description="Topic for quiz")
    difficulty: str = Field(default="Medium", description="Easy, Medium, or Hard")
    num_questions: int = Field(default=5, ge=5, le=10, description="Number of questions (5-10)")
    
    class Config:
        example = {
            "topic": "Python Lists",
            "difficulty": "Medium",
            "num_questions": 5
        }


class QuizOption(BaseModel):
    """Model for quiz answer options"""
    id: str
    text: str


class QuizQuestion(BaseModel):
    """Model for individual quiz question"""
    question_id: int
    question_text: str
    options: List[QuizOption]
    correct_answer: str
    explanation: str


class QuizResponse(BaseModel):
    """Response model for quiz data"""
    quiz_id: str
    topic: str
    difficulty: str
    total_questions: int
    questions: List[QuizQuestion]
    generated_at: str


class StandardResponse(BaseModel):
    """Standard API response format"""
    status: str
    message: str
    data: Optional[dict] = None


# ==================== MOCK AI LOGIC ====================
def generate_quiz_with_llm(topic: str, difficulty: str, num_questions: int) -> dict:
    """
    Generate quiz using LLM (Mock implementation)
    Replace with actual LLM call (HuggingFace, OpenAI, etc.)
    """
    
    # Difficulty multiplier for question complexity
    difficulty_map = {
        "Easy": 1,
        "Medium": 2,
        "Hard": 3
    }
    
    difficulty_level = difficulty_map.get(difficulty, 2)
    
    # Mock quiz data (In production, call actual LLM)
    mock_quizzes = {
        "python": [
            {
                "question": "What is the correct way to create a list in Python?",
                "options": [
                    {"id": "A", "text": "list = [1, 2, 3]"},
                    {"id": "B", "text": "list = (1, 2, 3)"},
                    {"id": "C", "text": "list = {1, 2, 3}"},
                    {"id": "D", "text": "list = 1, 2, 3"}
                ],
                "correct": "A",
                "explanation": "In Python, square brackets [] are used to create lists. Parentheses () create tuples, curly braces {} create sets."
            },
            {
                "question": "Which method adds a single item to a list?",
                "options": [
                    {"id": "A", "text": "add()"},
                    {"id": "B", "text": "append()"},
                    {"id": "C", "text": "insert()"},
                    {"id": "D", "text": "push()"}
                ],
                "correct": "B",
                "explanation": "append() adds a single element to the end of a list. insert() adds at a specific position. add() and push() are not list methods."
            },
            {
                "question": "What will be the output of len([1, 2, [3, 4, 5]])?",
                "options": [
                    {"id": "A", "text": "3"},
                    {"id": "B", "text": "5"},
                    {"id": "C", "text": "Error"},
                    {"id": "D", "text": "6"}
                ],
                "correct": "A",
                "explanation": "len() counts the number of top-level elements. The nested list [3, 4, 5] is one element, so total is 3."
            },
            {
                "question": "How do you remove the last element from a list in Python?",
                "options": [
                    {"id": "A", "text": "list.remove()"},
                    {"id": "B", "text": "list.pop()"},
                    {"id": "C", "text": "list.delete()"},
                    {"id": "D", "text": "list.discard()"}
                ],
                "correct": "B",
                "explanation": "pop() removes and returns the last element. remove() removes by value, delete() is not a method, discard() is for sets."
            },
            {
                "question": "What is list slicing in Python? (Advanced)",
                "options": [
                    {"id": "A", "text": "Cutting the list into pieces"},
                    {"id": "B", "text": "Extracting a subset of elements using index range"},
                    {"id": "C", "text": "Removing elements from the list"},
                    {"id": "D", "text": "Sorting the list"}
                ],
                "correct": "B",
                "explanation": "List slicing uses the syntax list[start:end] to extract a subset. It's a non-destructive operation that returns a new list."
            },
            {
                "question": "What does my_list[::2] do?",
                "options": [
                    {"id": "A", "text": "Returns every 2nd element starting from index 2"},
                    {"id": "B", "text": "Returns every 2nd element from start to end"},
                    {"id": "C", "text": "Returns elements from index 0 to 2"},
                    {"id": "D", "text": "Removes every 2nd element"}
                ],
                "correct": "B",
                "explanation": "The step parameter (::2) returns every 2nd element. my_list[::2] starts from 0, goes to the end, with a step of 2."
            },
        ],
        "javascript": [
            {
                "question": "What is the difference between let and var in JavaScript?",
                "options": [
                    {"id": "A", "text": "No difference, they are the same"},
                    {"id": "B", "text": "let is block-scoped, var is function-scoped"},
                    {"id": "C", "text": "var is faster than let"},
                    {"id": "D", "text": "let can be redeclared, var cannot"}
                ],
                "correct": "B",
                "explanation": "let is block-scoped and cannot be redeclared in the same scope. var is function-scoped and can be redeclared, which can lead to bugs."
            },
            {
                "question": "What will typeof null return?",
                "options": [
                    {"id": "A", "text": '"null"'},
                    {"id": "B", "text": '"object"'},
                    {"id": "C", "text": '"undefined"'},
                    {"id": "D", "text": 'Error'}
                ],
                "correct": "B",
                "explanation": "This is a famous JavaScript quirk. typeof null returns 'object', not 'null'. It's considered a bug in the language."
            },
        ]
    }
    
    # Get relevant quiz based on topic
    topic_lower = topic.lower()
    questions_pool = []
    
    for key in mock_quizzes:
        if key in topic_lower:
            questions_pool = mock_quizzes[key]
            break
    
    # If no match found, use Python as default
    if not questions_pool:
        questions_pool = mock_quizzes["python"]
    
    # Select required number of questions
    questions_pool = questions_pool[:num_questions]
    
    return {
        "questions": questions_pool,
        "topic": topic,
        "difficulty": difficulty
    }


# ==================== ROUTES ====================
@app.get("/")
def root():
    """Root endpoint - health check"""
    return {
        "status": "success",
        "message": "Quiz Generator Module is running",
        "module": "Module 2 - Quiz Generator"
    }


@app.post("/generate-quiz")
def generate_quiz(request: QuizRequest) -> dict:
    """
    Generate an MCQ quiz based on topic and difficulty
    
    Args:
        request: QuizRequest with topic, difficulty, and num_questions
        
    Returns:
        StandardResponse with quiz data
    """
    try:
        # Validate difficulty level
        if request.difficulty not in ["Easy", "Medium", "Hard"]:
            raise ValueError("Difficulty must be Easy, Medium, or Hard")
        
        # Generate quiz using LLM
        quiz_data = generate_quiz_with_llm(
            topic=request.topic,
            difficulty=request.difficulty,
            num_questions=request.num_questions
        )
        
        # Format questions
        formatted_questions = []
        for idx, q in enumerate(quiz_data["questions"], 1):
            options = [
                QuizOption(id=opt["id"], text=opt["text"])
                for opt in q["options"]
            ]
            
            question = QuizQuestion(
                question_id=idx,
                question_text=q["question"],
                options=options,
                correct_answer=q["correct"],
                explanation=q["explanation"]
            )
            formatted_questions.append(question)
        
        # Create quiz response
        quiz_response = QuizResponse(
            quiz_id=f"quiz_{int(datetime.now().timestamp())}",
            topic=request.topic,
            difficulty=request.difficulty,
            total_questions=len(formatted_questions),
            questions=formatted_questions,
            generated_at=datetime.now().isoformat()
        )
        
        return {
            "status": "success",
            "message": f"Quiz generated successfully with {len(formatted_questions)} questions",
            "data": quiz_response.dict()
        }
    
    except ValueError as e:
        return {
            "status": "error",
            "message": f"Validation error: {str(e)}",
            "data": None
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to generate quiz: {str(e)}",
            "data": None
        }


@app.post("/evaluate-answers")
def evaluate_answers(quiz_id: str, answers: dict) -> dict:
    """
    Evaluate user's quiz answers
    
    Args:
        quiz_id: ID of the quiz
        answers: Dictionary with question_id -> answer mapping
        
    Returns:
        StandardResponse with score and feedback
    """
    try:
        # Mock evaluation logic
        if not answers:
            raise ValueError("No answers provided")
        
        return {
            "status": "success",
            "message": "Answers evaluated successfully",
            "data": {
                "quiz_id": quiz_id,
                "score": 0,
                "feedback": "Feature coming soon - Answer evaluation in progress"
            }
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to evaluate answers: {str(e)}",
            "data": None
        }


@app.get("/quiz-topics")
def get_available_topics():
    """Get list of available quiz topics"""
    return {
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


# ==================== RUN ====================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
