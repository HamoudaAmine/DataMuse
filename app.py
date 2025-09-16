import streamlit as st
import json
import random
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="Interactive Quiz App",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
def initialize_session_state():
    if 'current_quiz' not in st.session_state:
        st.session_state.current_quiz = None
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'score' not in st.session_state:
        st.session_state.score = 0
    if 'user_answers' not in st.session_state:
        st.session_state.user_answers = []
    if 'quiz_started' not in st.session_state:
        st.session_state.quiz_started = False
    if 'quiz_completed' not in st.session_state:
        st.session_state.quiz_completed = False
    if 'start_time' not in st.session_state:
        st.session_state.start_time = None
    if 'user_stats' not in st.session_state:
        st.session_state.user_stats = {
            'total_quizzes': 0,
            'total_score': 0,
            'best_score': 0
        }
    if 'answer_submitted' not in st.session_state:
        st.session_state.answer_submitted = False
    if 'current_answer_feedback' not in st.session_state:
        st.session_state.current_answer_feedback = None

# Sample quiz data
QUIZ_DATA = {
    "General Knowledge": {
        "description": "Test your knowledge across various topics",
        "questions": [
            {
                "question": "What is the capital of France?",
                "options": ["London", "Berlin", "Paris", "Madrid"],
                "correct": 2,
                "explanation": "Paris is the capital and largest city of France."
            },
            {
                "question": "Which planet is known as the Red Planet?",
                "options": ["Venus", "Mars", "Jupiter", "Saturn"],
                "correct": 1,
                "explanation": "Mars is called the Red Planet due to its reddish appearance from iron oxide on its surface."
            },
            {
                "question": "What is the largest mammal in the world?",
                "options": ["African Elephant", "Blue Whale", "Giraffe", "Polar Bear"],
                "correct": 1,
                "explanation": "The Blue Whale is the largest animal ever known to have lived on Earth."
            },
            {
                "question": "In what year did World War II end?",
                "options": ["1944", "1945", "1946", "1947"],
                "correct": 1,
                "explanation": "World War II ended in 1945 with the surrender of Japan in September."
            },
            {
                "question": "What is the chemical symbol for gold?",
                "options": ["Go", "Gd", "Au", "Ag"],
                "correct": 2,
                "explanation": "Au comes from the Latin word 'aurum' meaning gold."
            }
        ]
    },
    "Science & Technology": {
        "description": "Challenge yourself with science and tech questions",
        "questions": [
            {
                "question": "What does CPU stand for?",
                "options": ["Computer Processing Unit", "Central Processing Unit", "Core Processing Unit", "Central Program Unit"],
                "correct": 1,
                "explanation": "CPU stands for Central Processing Unit, the main component that executes instructions in a computer."
            },
            {
                "question": "What is the speed of light in a vacuum?",
                "options": ["300,000 km/s", "299,792,458 m/s", "186,000 miles/s", "All of the above"],
                "correct": 3,
                "explanation": "The speed of light is approximately 299,792,458 meters per second, which equals about 300,000 km/s or 186,000 miles/s."
            },
            {
                "question": "Which programming language was created by Guido van Rossum?",
                "options": ["Java", "Python", "C++", "JavaScript"],
                "correct": 1,
                "explanation": "Python was created by Guido van Rossum and first released in 1991."
            },
            {
                "question": "What is the powerhouse of the cell?",
                "options": ["Nucleus", "Ribosome", "Mitochondria", "Endoplasmic Reticulum"],
                "correct": 2,
                "explanation": "Mitochondria are known as the powerhouse of the cell because they generate most of the cell's energy (ATP)."
            },
            {
                "question": "What does HTML stand for?",
                "options": ["Hypertext Markup Language", "High-level Text Markup Language", "Hyperlink and Text Markup Language", "Home Tool Markup Language"],
                "correct": 0,
                "explanation": "HTML stands for Hypertext Markup Language, used to create web pages."
            }
        ]
    },
    "History": {
        "description": "Journey through historical events and figures",
        "questions": [
            {
                "question": "Who was the first President of the United States?",
                "options": ["Thomas Jefferson", "John Adams", "George Washington", "Benjamin Franklin"],
                "correct": 2,
                "explanation": "George Washington served as the first President of the United States from 1789 to 1797."
            },
            {
                "question": "In which year did the Berlin Wall fall?",
                "options": ["1987", "1988", "1989", "1990"],
                "correct": 2,
                "explanation": "The Berlin Wall fell on November 9, 1989, marking a significant moment in the end of the Cold War."
            },
            {
                "question": "Which ancient wonder of the world was located in Alexandria?",
                "options": ["Colossus of Rhodes", "Lighthouse of Alexandria", "Hanging Gardens", "Temple of Artemis"],
                "correct": 1,
                "explanation": "The Lighthouse of Alexandria (Pharos of Alexandria) was one of the Seven Wonders of the Ancient World."
            },
            {
                "question": "Who painted the ceiling of the Sistine Chapel?",
                "options": ["Leonardo da Vinci", "Raphael", "Michelangelo", "Donatello"],
                "correct": 2,
                "explanation": "Michelangelo painted the famous ceiling of the Sistine Chapel between 1508 and 1512."
            },
            {
                "question": "The Industrial Revolution began in which country?",
                "options": ["France", "Germany", "United States", "England"],
                "correct": 3,
                "explanation": "The Industrial Revolution began in England in the late 18th century."
            }
        ]
    },
    "Sports": {
        "description": "Test your sports knowledge and trivia",
        "questions": [
            {
                "question": "How many players are on a basketball team on the court at one time?",
                "options": ["4", "5", "6", "7"],
                "correct": 1,
                "explanation": "Each basketball team has 5 players on the court at any given time."
            },
            {
                "question": "In which sport would you perform a slam dunk?",
                "options": ["Volleyball", "Tennis", "Basketball", "Badminton"],
                "correct": 2,
                "explanation": "A slam dunk is a type of shot in basketball where a player jumps and forcefully throws the ball through the hoop."
            },
            {
                "question": "How often are the Summer Olympic Games held?",
                "options": ["Every 2 years", "Every 3 years", "Every 4 years", "Every 5 years"],
                "correct": 2,
                "explanation": "The Summer Olympic Games are held every 4 years."
            },
            {
                "question": "What is the maximum score possible in ten-pin bowling?",
                "options": ["200", "250", "300", "350"],
                "correct": 2,
                "explanation": "A perfect game in ten-pin bowling consists of 12 strikes and scores exactly 300 points."
            },
            {
                "question": "In soccer, how many players are on the field for each team?",
                "options": ["10", "11", "12", "13"],
                "correct": 1,
                "explanation": "Each soccer team has 11 players on the field, including the goalkeeper."
            }
        ]
    }
}

def main():
    initialize_session_state()
    
    st.title("🧠 Interactive Quiz App")
    st.markdown("**Test your knowledge across various topics and track your progress!**")
    
    # Sidebar for quiz selection and stats
    with st.sidebar:
        st.header("🎯 Quiz Selection")
        
        # Display user stats
        if st.session_state.user_stats['total_quizzes'] > 0:
            st.subheader("📊 Your Stats")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Quizzes Taken", st.session_state.user_stats['total_quizzes'])
                st.metric("Best Score", f"{st.session_state.user_stats['best_score']}%")
            with col2:
                avg_score = st.session_state.user_stats['total_score'] / st.session_state.user_stats['total_quizzes']
                st.metric("Average Score", f"{avg_score:.1f}%")
        
        st.markdown("---")
        
        # Quiz category selection
        if not st.session_state.quiz_started:
            st.subheader("Choose a Quiz Category")
            
            for category, data in QUIZ_DATA.items():
                if st.button(f"📚 {category}", key=f"cat_{category}", use_container_width=True):
                    start_quiz(category)
                st.caption(data['description'])
                st.markdown("")
        
        else:
            # Show current quiz progress
            st.subheader("🏃 Quiz in Progress")
            if st.session_state.current_quiz:
                st.write(f"**Category:** {st.session_state.current_quiz}")
                progress = st.session_state.current_question / len(QUIZ_DATA[st.session_state.current_quiz]['questions'])
                st.progress(progress)
                st.write(f"Question {st.session_state.current_question + 1} of {len(QUIZ_DATA[st.session_state.current_quiz]['questions'])}")
                
                if st.button("🔄 Restart Quiz", type="secondary", use_container_width=True):
                    restart_quiz()
    
    # Main content area
    if not st.session_state.quiz_started and not st.session_state.quiz_completed:
        show_welcome_screen()
    elif st.session_state.quiz_started and not st.session_state.quiz_completed:
        show_quiz_question()
    elif st.session_state.quiz_completed:
        show_quiz_results()

def show_welcome_screen():
    """Display the welcome screen with quiz options"""
    st.markdown("""
    ## 🎉 Welcome to the Interactive Quiz App!
    
    Choose from various quiz categories to test your knowledge:
    
    ### Available Categories:
    """)
    
    # Display quiz categories in a grid
    cols = st.columns(2)
    
    for i, (category, data) in enumerate(QUIZ_DATA.items()):
        with cols[i % 2]:
            with st.container():
                st.markdown(f"### 📖 {category}")
                st.write(data['description'])
                st.write(f"**Questions:** {len(data['questions'])}")
                if st.button(f"Start {category} Quiz", key=f"start_{category}", use_container_width=True):
                    start_quiz(category)
                st.markdown("")
    
    st.markdown("""
    ### 🏆 How it Works:
    1. Select a quiz category from the sidebar or above
    2. Answer multiple-choice questions
    3. Get immediate feedback and explanations
    4. View your final score and track your progress
    5. Challenge yourself with different categories!
    """)

def start_quiz(category):
    """Initialize a new quiz"""
    st.session_state.current_quiz = category
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.user_answers = []
    st.session_state.quiz_started = True
    st.session_state.quiz_completed = False
    st.session_state.start_time = time.time()
    st.session_state.answer_submitted = False
    st.session_state.current_answer_feedback = None
    st.rerun()

def restart_quiz():
    """Restart the current quiz"""
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.user_answers = []
    st.session_state.quiz_started = False
    st.session_state.quiz_completed = False
    st.session_state.current_quiz = None
    st.session_state.start_time = None
    st.session_state.answer_submitted = False
    st.session_state.current_answer_feedback = None
    st.rerun()

def show_quiz_question():
    """Display the current quiz question"""
    if not st.session_state.current_quiz:
        return
    
    questions = QUIZ_DATA[st.session_state.current_quiz]['questions']
    current_q = questions[st.session_state.current_question]
    
    # Question header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f"## Question {st.session_state.current_question + 1}")
    with col2:
        # Timer (optional feature)
        if st.session_state.start_time:
            elapsed = time.time() - st.session_state.start_time
            st.metric("⏱️ Time", f"{int(elapsed)}s")
    
    # Question text
    st.markdown(f"### {current_q['question']}")
    
    # Show feedback if answer was submitted
    if st.session_state.answer_submitted and st.session_state.current_answer_feedback:
        show_answer_feedback()
    else:
        # Answer options form
        with st.form(key=f"question_{st.session_state.current_question}"):
            st.markdown("**Choose your answer:**")
            
            user_choice = st.radio(
                "Options:",
                options=range(len(current_q['options'])),
                format_func=lambda x: f"{chr(65+x)}. {current_q['options'][x]}",
                key=f"answer_{st.session_state.current_question}"
            )
            
            col1, col2, col3 = st.columns([1, 1, 2])
            
            with col2:
                submitted = st.form_submit_button("Submit Answer", type="primary", use_container_width=True)
            
            if submitted:
                process_answer(user_choice, current_q)

def process_answer(user_choice, current_question):
    """Process the user's answer and store feedback"""
    correct_answer = current_question['correct']
    is_correct = user_choice == correct_answer
    
    # Store the user's answer
    st.session_state.user_answers.append({
        'question': current_question['question'],
        'user_answer': user_choice,
        'correct_answer': correct_answer,
        'is_correct': is_correct,
        'explanation': current_question['explanation']
    })
    
    # Update score
    if is_correct:
        st.session_state.score += 1
    
    # Store feedback for display outside form
    st.session_state.current_answer_feedback = {
        'is_correct': is_correct,
        'correct_answer': correct_answer,
        'explanation': current_question['explanation'],
        'options': current_question['options']
    }
    
    # Mark answer as submitted
    st.session_state.answer_submitted = True
    st.rerun()

def show_answer_feedback():
    """Display feedback for the submitted answer"""
    feedback = st.session_state.current_answer_feedback
    
    st.markdown("---")
    
    if feedback['is_correct']:
        st.success("🎉 Correct!")
    else:
        st.error("❌ Incorrect")
        st.write(f"**Correct answer:** {chr(65+feedback['correct_answer'])}. {feedback['options'][feedback['correct_answer']]}")
    
    st.info(f"**Explanation:** {feedback['explanation']}")
    
    # Navigation buttons (outside form)
    col1, col2, col3 = st.columns([1, 1, 1])
    
    # Move to next question or finish quiz
    if st.session_state.current_question < len(QUIZ_DATA[st.session_state.current_quiz]['questions']) - 1:
        with col2:
            if st.button("➡️ Next Question", type="primary", use_container_width=True):
                move_to_next_question()
    else:
        with col2:
            if st.button("🏁 Finish Quiz", type="primary", use_container_width=True):
                finish_quiz()

def move_to_next_question():
    """Move to the next question"""
    st.session_state.current_question += 1
    st.session_state.answer_submitted = False
    st.session_state.current_answer_feedback = None
    st.rerun()

def finish_quiz():
    """Complete the quiz and show results"""
    st.session_state.quiz_started = False
    st.session_state.quiz_completed = True
    
    # Calculate final score percentage
    total_questions = len(QUIZ_DATA[st.session_state.current_quiz]['questions'])
    score_percentage = (st.session_state.score / total_questions) * 100
    
    # Update user stats
    st.session_state.user_stats['total_quizzes'] += 1
    st.session_state.user_stats['total_score'] += score_percentage
    if score_percentage > st.session_state.user_stats['best_score']:
        st.session_state.user_stats['best_score'] = score_percentage
    
    st.rerun()

def show_quiz_results():
    """Display quiz results and analysis"""
    if not st.session_state.current_quiz:
        return
    
    total_questions = len(QUIZ_DATA[st.session_state.current_quiz]['questions'])
    score_percentage = (st.session_state.score / total_questions) * 100
    
    # Results header
    st.markdown("## 🎊 Quiz Completed!")
    
    # Score display
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Score", f"{st.session_state.score}/{total_questions}")
    
    with col2:
        st.metric("Percentage", f"{score_percentage:.1f}%")
    
    with col3:
        if st.session_state.start_time:
            total_time = int(time.time() - st.session_state.start_time)
            st.metric("Time Taken", f"{total_time}s")
    
    # Performance badge
    st.markdown("### 🏆 Performance")
    if score_percentage >= 90:
        st.success("🌟 Excellent! Outstanding performance!")
    elif score_percentage >= 70:
        st.info("👍 Good job! Well done!")
    elif score_percentage >= 50:
        st.warning("📚 Not bad! Room for improvement.")
    else:
        st.error("💪 Keep practicing! You'll improve with time.")
    
    # Detailed results
    st.markdown("### 📋 Detailed Results")
    
    for i, answer in enumerate(st.session_state.user_answers):
        with st.expander(f"Question {i+1}: {answer['question'][:50]}..." if len(answer['question']) > 50 else f"Question {i+1}: {answer['question']}"):
            if answer['is_correct']:
                st.success("✅ Correct")
            else:
                st.error("❌ Incorrect")
                options = QUIZ_DATA[st.session_state.current_quiz]['questions'][i]['options']
                st.write(f"**Your answer:** {chr(65+answer['user_answer'])}. {options[answer['user_answer']]}")
                st.write(f"**Correct answer:** {chr(65+answer['correct_answer'])}. {options[answer['correct_answer']]}")
            
            st.write(f"**Explanation:** {answer['explanation']}")
    
    # Action buttons
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Retake Quiz", type="secondary", use_container_width=True):
            start_quiz(st.session_state.current_quiz)
    
    with col2:
        if st.button("📚 Choose New Quiz", type="primary", use_container_width=True):
            restart_quiz()
    
    with col3:
        # Download results (simple text format)
        if st.button("📄 Download Results", use_container_width=True):
            results_text = generate_results_text()
            st.download_button(
                label="💾 Download",
                data=results_text,
                file_name=f"quiz_results_{st.session_state.current_quiz}_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                mime="text/plain"
            )

def generate_results_text():
    """Generate downloadable results text"""
    total_questions = len(QUIZ_DATA[st.session_state.current_quiz]['questions'])
    score_percentage = (st.session_state.score / total_questions) * 100
    
    results = f"""QUIZ RESULTS
============
Category: {st.session_state.current_quiz}
Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}
Score: {st.session_state.score}/{total_questions} ({score_percentage:.1f}%)

DETAILED ANSWERS:
"""
    
    for i, answer in enumerate(st.session_state.user_answers):
        results += f"\nQuestion {i+1}: {answer['question']}\n"
        options = QUIZ_DATA[st.session_state.current_quiz]['questions'][i]['options']
        results += f"Your answer: {chr(65+answer['user_answer'])}. {options[answer['user_answer']]}\n"
        results += f"Correct answer: {chr(65+answer['correct_answer'])}. {options[answer['correct_answer']]}\n"
        results += f"Result: {'✓ Correct' if answer['is_correct'] else '✗ Incorrect'}\n"
        results += f"Explanation: {answer['explanation']}\n"
        results += "-" * 50 + "\n"
    
    return results

if __name__ == "__main__":
    main()