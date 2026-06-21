"""
Module 2 - Quiz Generator Frontend
Streamlit UI for generating and displaying MCQ quizzes
"""

import streamlit as st
import requests
import json
from typing import List, Dict
import time

# ==================== PAGE CONFIGURATION ====================
st.set_page_config(
    page_title="Quiz Generator",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .quiz-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin-bottom: 20px;
    }
    .question-box {
        background: #f0f2f6;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 10px 0;
    }
    .option-box {
        background: white;
        padding: 12px;
        border-radius: 6px;
        margin: 8px 0;
        border: 2px solid #e0e0e0;
        cursor: pointer;
        transition: all 0.3s;
    }
    .option-box:hover {
        border-color: #667eea;
        background: #f9f9f9;
    }
    .correct-answer {
        border: 2px solid #4caf50;
        background: #f1f8f4;
    }
    .wrong-answer {
        border: 2px solid #f44336;
        background: #fef1f0;
    }
    .explanation {
        background: #e3f2fd;
        padding: 10px;
        border-radius: 6px;
        margin-top: 10px;
        border-left: 4px solid #2196f3;
    }
    </style>
""", unsafe_allow_html=True)

# ==================== SESSION STATE ====================
if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = None
if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False

# ==================== CONFIGURATION ====================
BACKEND_URL = "http://localhost:8002"  # Change if backend runs on different port

# ==================== HELPER FUNCTIONS ====================
def call_backend(endpoint: str, method: str = "GET", data: dict = None) -> dict:
    """Call FastAPI backend and handle errors"""
    try:
        url = f"{BACKEND_URL}{endpoint}"
        
        if method == "GET":
            response = requests.get(url, timeout=10)
        elif method == "POST":
            response = requests.post(url, json=data, timeout=10)
        else:
            return {"status": "error", "message": "Invalid HTTP method"}
        
        return response.json()
    except requests.exceptions.ConnectionError:
        return {
            "status": "error",
            "message": f"Cannot connect to backend at {BACKEND_URL}. Make sure FastAPI server is running on port 8002."
        }
    except Exception as e:
        return {"status": "error", "message": f"Error: {str(e)}"}


def generate_quiz(topic: str, difficulty: str, num_questions: int) -> bool:
    """Generate quiz by calling backend"""
    st.session_state.quiz_submitted = False
    st.session_state.user_answers = {}
    
    with st.spinner("🔄 Generating quiz with AI..."):
        response = call_backend(
            endpoint="/generate-quiz",
            method="POST",
            data={
                "topic": topic,
                "difficulty": difficulty,
                "num_questions": num_questions
            }
        )
    
    if response.get("status") == "success":
        st.session_state.quiz_data = response.get("data")
        st.success(response.get("message"))
        return True
    else:
        st.error(f"❌ {response.get('message', 'Failed to generate quiz')}")
        return False


def display_quiz():
    """Display the generated quiz with interactive options"""
    if not st.session_state.quiz_data:
        st.warning("No quiz data available. Generate a quiz first.")
        return
    
    quiz = st.session_state.quiz_data
    
    # Quiz header
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📚 Topic", quiz["topic"])
    with col2:
        st.metric("⚡ Difficulty", quiz["difficulty"])
    with col3:
        st.metric("❓ Questions", quiz["total_questions"])
    
    st.divider()
    
    # Display questions
    for question in quiz["questions"]:
        q_id = question["question_id"]
        
        with st.container():
            st.markdown(f"### Question {q_id}: {question['question_text']}")
            
            # Display options
            selected_option = st.radio(
                label="Select your answer:",
                options=[f"{opt['id']}) {opt['text']}" for opt in question["options"]],
                key=f"q_{q_id}",
                index=None
            )
            
            # Store user answer
            if selected_option:
                answer_id = selected_option.split(")")[0]
                st.session_state.user_answers[q_id] = answer_id
            
            # Show explanation after submission (optional)
            if st.session_state.quiz_submitted:
                correct_answer = question["correct_answer"]
                user_answer = st.session_state.user_answers.get(q_id, "Not answered")
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    if user_answer == correct_answer:
                        st.success(f"✅ Correct! You selected {user_answer}")
                    else:
                        st.error(f"❌ Incorrect. You selected {user_answer}, correct answer is {correct_answer}")
                
                with col2:
                    st.info(f"📖 {question['explanation']}")
            
            st.divider()


def submit_quiz() -> Dict:
    """Submit quiz and get results"""
    if len(st.session_state.user_answers) != len(st.session_state.quiz_data["questions"]):
        st.warning("⚠️ Please answer all questions before submitting!")
        return None
    
    # Calculate score
    correct_count = 0
    total_questions = len(st.session_state.quiz_data["questions"])
    
    for question in st.session_state.quiz_data["questions"]:
        q_id = question["question_id"]
        if st.session_state.user_answers.get(q_id) == question["correct_answer"]:
            correct_count += 1
    
    score = (correct_count / total_questions) * 100
    
    st.session_state.quiz_submitted = True
    
    return {
        "correct": correct_count,
        "total": total_questions,
        "score": score
    }


def display_results(results: Dict):
    """Display quiz results with score and performance"""
    st.markdown("---")
    st.markdown("## 📊 Quiz Results")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Score", f"{results['score']:.1f}%")
    with col2:
        st.metric("Correct Answers", f"{results['correct']}/{results['total']}")
    with col3:
        if results['score'] >= 80:
            st.metric("Performance", "🌟 Excellent")
        elif results['score'] >= 60:
            st.metric("Performance", "👍 Good")
        else:
            st.metric("Performance", "📈 Keep practicing")
    
    st.divider()
    
    # Performance feedback
    if results['score'] >= 80:
        st.success("🎉 Excellent performance! You have a strong grasp of this topic.")
    elif results['score'] >= 60:
        st.info("👍 Good job! Review the explanations to improve further.")
    else:
        st.warning("📚 Consider reviewing the material. Practice makes perfect!")


# ==================== MAIN UI ====================
def main():
    # Header
    st.markdown("<div class='quiz-container'><h1>📝 Quiz Generator Module</h1><p>AI-Powered MCQ Quiz Generation Platform</p></div>", unsafe_allow_html=True)
    
    # Sidebar - Quiz Configuration
    with st.sidebar:
        st.header("⚙️ Quiz Configuration")
        
        # Check backend connection
        with st.spinner("Checking backend connection..."):
            health = call_backend("/")
        
        if health.get("status") != "success":
            st.error("❌ Backend not connected. Start FastAPI server first.")
            st.code("python quiz_generator_backend.py", language="bash")
            return
        
        st.success("✅ Backend connected")
        
        st.divider()
        
        # Topic input
        topic = st.text_input(
            "📚 Enter Topic:",
            placeholder="e.g., Python Lists, JavaScript, Data Structures",
            help="The topic for which you want to generate a quiz"
        )
        
        # Get available topics
        topics_response = call_backend("/quiz-topics")
        if topics_response.get("status") == "success":
            available_topics = topics_response.get("data", {}).get("topics", [])
            topic_select = st.selectbox(
                "Or select from available topics:",
                available_topics,
                index=None
            )
            if topic_select and not topic:
                topic = topic_select
        
        # Difficulty selection
        difficulty = st.radio(
            "⚡ Select Difficulty:",
            ["Easy", "Medium", "Hard"],
            horizontal=True,
            help="Quiz difficulty level affects question complexity"
        )
        
        # Number of questions
        num_questions = st.slider(
            "❓ Number of Questions:",
            min_value=5,
            max_value=10,
            value=5,
            step=1,
            help="Generate 5-10 questions per quiz"
        )
        
        st.divider()
        
        # Generate button
        if st.button("🚀 Generate Quiz", type="primary", use_container_width=True):
            if not topic:
                st.error("Please enter or select a topic first!")
            else:
                if generate_quiz(topic, difficulty, num_questions):
                    st.rerun()
    
    # Main content area
    if st.session_state.quiz_data:
        # Display quiz
        display_quiz()
        
        # Submit button
        col1, col2 = st.columns([1, 1])
        
        with col1:
            if st.button("✅ Submit Quiz", type="primary", use_container_width=True):
                results = submit_quiz()
                if results:
                    st.rerun()
        
        with col2:
            if st.button("🔄 Generate New Quiz", use_container_width=True):
                st.session_state.quiz_data = None
                st.session_state.user_answers = {}
                st.session_state.quiz_submitted = False
                st.rerun()
        
        # Display results if submitted
        if st.session_state.quiz_submitted:
            results = {
                "correct": sum(1 for q in st.session_state.quiz_data["questions"] 
                             if st.session_state.user_answers.get(q["question_id"]) == q["correct_answer"]),
                "total": len(st.session_state.quiz_data["questions"])
            }
            results["score"] = (results["correct"] / results["total"]) * 100
            display_results(results)
    
    else:
        # Welcome message when no quiz is loaded
        st.info("""
        ### Welcome to Quiz Generator! 👋
        
        **How to use:**
        1. Enter a topic or select from available topics in the sidebar
        2. Choose difficulty level (Easy, Medium, Hard)
        3. Set number of questions (5-10)
        4. Click "Generate Quiz" to create your personalized quiz
        5. Answer all questions and submit to get your score
        
        **Features:**
        - ✨ AI-powered quiz generation
        - 📊 Instant scoring and feedback
        - 📚 Detailed explanations for each answer
        - 🎯 Multiple difficulty levels
        
        Get started by configuring your quiz in the sidebar! →
        """)
        
        # Show some example topics
        st.divider()
        st.subheader("📖 Popular Topics")
        
        example_topics = ["Python Lists", "JavaScript Basics", "Data Structures", "Web Development"]
        cols = st.columns(len(example_topics))
        
        for col, topic in zip(cols, example_topics):
            with col:
                if st.button(f"Try: {topic}", use_container_width=True, key=f"example_{topic}"):
                    st.session_state.topic_example = topic
                    st.rerun()
    
    # Footer
    st.divider()
    st.markdown("""
    <div style='text-align: center; color: gray; font-size: 12px;'>
        <p>Module 2 - Quiz Generator | AIIMS Internship Project</p>
        <p>Developed by: Nainsee | Powered by FastAPI + Streamlit</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
