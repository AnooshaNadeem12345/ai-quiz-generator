# Quiz Generator - Quick Start Guide 🚀

## 5-Minute Quick Start

### Step 1: Install Dependencies (1 minute)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### Step 2: Start Backend (1 minute)
```bash
# Terminal 1 - Keep this running
python quiz_generator_backend.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8002
```

### Step 3: Start Frontend (1 minute)
```bash
# Terminal 2 - New terminal with venv activated
streamlit run quiz_generator_frontend.py
```

You should see:
```
You can now view your Streamlit app in your browser.
  URL: http://localhost:8501
```

### Step 4: Use the Application (2 minutes)
1. Open browser to `http://localhost:8501`
2. Enter a topic (e.g., "Python Lists")
3. Select difficulty (Easy/Medium/Hard)
4. Choose number of questions (5-10)
5. Click "Generate Quiz"
6. Answer questions
7. Click "Submit Quiz" to see results

---

## Quick Test Examples

### Test 1: Using cURL

#### Generate a Quiz
```bash
curl -X POST "http://localhost:8002/generate-quiz" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Python Lists",
    "difficulty": "Medium",
    "num_questions": 5
  }'
```

#### Get Available Topics
```bash
curl -X GET "http://localhost:8002/quiz-topics"
```

#### Health Check
```bash
curl -X GET "http://localhost:8002/"
```

---

### Test 2: Using Python

Create a file called `test_quiz_api.py`:

```python
import requests
import json

BASE_URL = "http://localhost:8002"

def test_health_check():
    """Test if backend is running"""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_get_topics():
    """Get available topics"""
    print("Getting available topics...")
    response = requests.get(f"{BASE_URL}/quiz-topics")
    data = response.json()
    print(f"Topics: {data['data']['topics']}\n")
    return data['data']['topics']

def test_generate_quiz(topic="Python Lists", difficulty="Medium", num_questions=3):
    """Generate a quiz"""
    print(f"Generating quiz: {topic} ({difficulty}) with {num_questions} questions...")
    response = requests.post(
        f"{BASE_URL}/generate-quiz",
        json={
            "topic": topic,
            "difficulty": difficulty,
            "num_questions": num_questions
        }
    )
    
    data = response.json()
    print(f"Status: {data['status']}")
    print(f"Message: {data['message']}")
    
    if data['status'] == 'success':
        quiz = data['data']
        print(f"\nQuiz ID: {quiz['quiz_id']}")
        print(f"Total Questions: {quiz['total_questions']}\n")
        
        # Print first question
        q = quiz['questions'][0]
        print(f"Sample Question:\n{q['question_text']}")
        for opt in q['options']:
            print(f"  {opt['id']}) {opt['text']}")
        print(f"Correct Answer: {q['correct_answer']}")
        print(f"Explanation: {q['explanation']}\n")
    
    return data

def test_generate_easy_quiz():
    """Generate easy quiz"""
    print("=" * 50)
    print("Generating EASY quiz...")
    print("=" * 50)
    test_generate_quiz(topic="JavaScript", difficulty="Easy", num_questions=3)

def test_generate_hard_quiz():
    """Generate hard quiz"""
    print("=" * 50)
    print("Generating HARD quiz...")
    print("=" * 50)
    test_generate_quiz(topic="Data Structures", difficulty="Hard", num_questions=3)

def run_all_tests():
    """Run all tests"""
    print("\n" + "=" * 50)
    print("QUIZ GENERATOR - API TESTS")
    print("=" * 50 + "\n")
    
    # Test 1: Health check
    test_health_check()
    
    # Test 2: Get topics
    test_get_topics()
    
    # Test 3: Generate medium quiz
    print("=" * 50)
    print("Generating MEDIUM quiz...")
    print("=" * 50)
    test_generate_quiz()
    
    # Test 4: Generate easy quiz
    test_generate_easy_quiz()
    
    # Test 5: Generate hard quiz
    test_generate_hard_quiz()
    
    print("\n" + "=" * 50)
    print("All tests completed!")
    print("=" * 50)

if __name__ == "__main__":
    try:
        run_all_tests()
    except requests.exceptions.ConnectionError:
        print("❌ Error: Cannot connect to backend!")
        print("Make sure FastAPI backend is running: python quiz_generator_backend.py")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
```

Run the tests:
```bash
python test_quiz_api.py
```

---

### Test 3: Using Postman

1. **Open Postman**
2. **Create a new request**
3. **Set method to POST**
4. **URL:** `http://localhost:8002/generate-quiz`
5. **Headers:** Add `Content-Type: application/json`
6. **Body (raw):**
```json
{
  "topic": "Machine Learning",
  "difficulty": "Hard",
  "num_questions": 5
}
```
7. **Click Send**

---

## Troubleshooting Quick Fixes

### Issue: "Cannot connect to backend"
```bash
# Check if backend is running
# Terminal should show: "Uvicorn running on http://0.0.0.0:8002"

# If not, restart backend:
python quiz_generator_backend.py
```

### Issue: "Module not found"
```bash
# Make sure you installed requirements:
pip install -r requirements.txt

# Verify installation:
pip list | grep fastapi
pip list | grep streamlit
```

### Issue: "Port already in use"
```bash
# Check which process is using port 8002
# Windows:
netstat -ano | findstr :8002

# macOS/Linux:
lsof -i :8002

# Kill the process or use a different port:
python quiz_generator_backend.py --port 8003
```

### Issue: Virtual environment not activated
```bash
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# Should see (venv) in your terminal prompt
```

---

## Feature Demo Scenarios

### Scenario 1: Study Session
```
1. Generate an Easy quiz on "Python Basics" (5 questions)
2. Answer all questions
3. Review explanations
4. Generate another Medium quiz to challenge yourself
```

### Scenario 2: Interview Prep
```
1. Generate Hard quizzes on "Data Structures" (10 questions)
2. Time yourself (5 minutes per quiz)
3. Review explanations for incorrect answers
4. Repeat until you're confident
```

### Scenario 3: Topic Exploration
```
1. Generate Medium quizzes on different topics
2. Explore various learning areas
3. Identify areas that need improvement
4. Generate Hard quizzes for weak areas
```

---

## API Response Examples

### Successful Quiz Generation
```json
{
  "status": "success",
  "message": "Quiz generated successfully with 3 questions",
  "data": {
    "quiz_id": "quiz_1705331445",
    "topic": "Python Lists",
    "difficulty": "Medium",
    "total_questions": 3,
    "questions": [
      {
        "question_id": 1,
        "question_text": "What is the correct way to create a list in Python?",
        "options": [
          {"id": "A", "text": "list = [1, 2, 3]"},
          {"id": "B", "text": "list = (1, 2, 3)"},
          {"id": "C", "text": "list = {1, 2, 3}"},
          {"id": "D", "text": "list = 1, 2, 3"}
        ],
        "correct_answer": "A",
        "explanation": "Square brackets [] are used for lists in Python..."
      }
    ]
  }
}
```

### Error Response
```json
{
  "status": "error",
  "message": "Validation error: Difficulty must be Easy, Medium, or Hard",
  "data": null
}
```

---

## Integration Examples

### JavaScript Integration
```javascript
async function generateQuiz() {
  const topic = document.getElementById('topic').value;
  const difficulty = document.getElementById('difficulty').value;
  const numQuestions = 5;
  
  const response = await fetch('http://localhost:8002/generate-quiz', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      topic: topic,
      difficulty: difficulty,
      num_questions: numQuestions
    })
  });
  
  const data = await response.json();
  displayQuiz(data.data);
}
```

### Python Integration
```python
import requests

def get_quiz(topic, difficulty, num_questions):
    response = requests.post(
        'http://localhost:8002/generate-quiz',
        json={
            'topic': topic,
            'difficulty': difficulty,
            'num_questions': num_questions
        }
    )
    return response.json()

# Usage
quiz = get_quiz('JavaScript', 'Hard', 8)
if quiz['status'] == 'success':
    print(f"Generated {quiz['data']['total_questions']} questions")
```

---

## Performance Tips

1. **Cache Topics List** - Don't fetch `/quiz-topics` every time
2. **Show Loading Spinner** - Quiz generation takes 2-5 seconds
3. **Validate Input** - Check before sending to backend
4. **Handle Errors Gracefully** - Show user-friendly error messages
5. **Reuse Quiz IDs** - Store quiz_id for answer evaluation

---

## Next Steps

1. ✅ Run the application locally
2. ✅ Generate a few sample quizzes
3. ✅ Test the API with different parameters
4. ✅ Review the full API documentation in `API_DOCUMENTATION.md`
5. ✅ Explore the code in `quiz_generator_backend.py`
6. ✅ Check out `quiz_generator_frontend.py` for UI implementation
7. 🔄 Integrate with real LLM for production use

---

## Support

- **Quick Questions?** Check this file first
- **API Questions?** See `API_DOCUMENTATION.md`
- **Code Questions?** See `README_QUIZ_GENERATOR.md`
- **Module Owner:** Nainsee
- **Project Manager:** Engr. Kashif Mujeeb

---

Happy Learning! 📚✨
