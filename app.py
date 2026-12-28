import streamlit as st
from google import genai
import json

# ==========================================
# STUDYMATE AI - PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Connect to Gemini AI
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

# ==========================================
# PREMIUM DARK PURPLE DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top right, #241344 0%, #10101d 42%, #090910 100%);
    color: #f5f3ff;
}
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #100c20 0%, #17112b 100%);
    border-right: 1px solid #39245c;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
}
h1, h2, h3 {
    color: #ffffff !important;
}
p, label, [data-testid="stMarkdownContainer"] {
    color: #e8e1f7;
}
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #7028e8, #a855f7);
    color: #ffffff;
    border: 1px solid #9154e9;
    border-radius: 12px;
    padding: 0.55rem 1.1rem;
    font-weight: 600;
    transition: all 0.2s ease;
}
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(90deg, #8b45ff, #c084fc);
    border-color: #c084fc;
    box-shadow: 0 0 18px #873cff70;
    color: white;
}
.stTextInput input,
.stTextArea textarea,
.stDateInput input,
.stNumberInput input,
[data-baseweb="select"] > div {
    background-color: #211936;
    color: #ffffff;
    border: 1px solid #593b83;
    border-radius: 10px;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(27, 21, 48, 0.88);
    border: 1px solid #38245c;
    border-radius: 16px;
    padding: 8px;
}
hr {
    border-color: #38245c;
}
[data-testid="stMetric"] {
    background: #1b1530;
    border: 1px solid #38245c;
    border-radius: 14px;
    padding: 14px;
}
[data-testid="stAlert"] {
    border-radius: 12px;
}
div[data-testid="stRadio"] label {
    color: #eee7ff;
}
.hero {
    background: linear-gradient(115deg, rgba(112,40,232,.28), rgba(168,85,247,.12));
    border: 1px solid #6840a0;
    border-radius: 22px;
    padding: 30px;
    margin: 10px 0 24px 0;
}
.hero-kicker {
    color: #c4a5fd;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}
.hero-title {
    color: #ffffff;
    font-size: 2.35rem;
    font-weight: 800;
    margin: 8px 0;
}
.hero-copy {
    color: #ded3f5;
    font-size: 1.05rem;
}
.feature-card {
    background: linear-gradient(145deg, #211936, #171329);
    border: 1px solid #49316d;
    border-radius: 18px;
    padding: 20px;
    min-height: 170px;
}
.feature-icon {
    font-size: 1.8rem;
}
.feature-title {
    color: #ffffff;
    font-size: 1.12rem;
    font-weight: 700;
    margin: 8px 0;
}
.feature-copy {
    color: #cfc4e7;
    font-size: 0.92rem;
}
.small-muted {
    color: #b9a9d4;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:
    st.markdown("# 🎓 StudyMate AI")
    st.markdown("<p class='small-muted'>Your personal AI learning assistant</p>", unsafe_allow_html=True)
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Home",
            "🤖 Ask AI",
            "📚 Summarize Notes",
            "📝 MCQ Quiz",
            "📅 Study Planner",
            "ℹ️ About"
        ],
        label_visibility="visible"
    )

    st.divider()
    st.markdown("**Powered by Gemini AI**")
    st.markdown("<p class='small-muted'>Learn smarter. Prepare better.</p>", unsafe_allow_html=True)

# ==========================================
# HOME PAGE
# ==========================================

if page == "🏠 Home":
    st.markdown("""
    <div class="hero">
        <div class="hero-kicker">Your AI-powered study companion</div>
        <div class="hero-title">Welcome to StudyMate AI ✨</div>
        <div class="hero-copy">
            Make studying easier with AI-powered answers, notes, quizzes,
            and personalized study plans — all in one place.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Your learning toolkit")
    st.write("Choose a tool from the navigation menu on the left.")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🤖</div>
            <div class="feature-title">AI Question Answering</div>
            <div class="feature-copy">Ask study-related questions and get clear explanations in simple English.</div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📚</div>
            <div class="feature-title">AI Notes Summarizer</div>
            <div class="feature-copy">Turn long study notes into shorter summaries with headings and key points.</div>
        </div>
        """, unsafe_allow_html=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📝</div>
            <div class="feature-title">Interactive MCQ Quiz</div>
            <div class="feature-copy">Generate practice questions, submit your answers, and review your score.</div>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📅</div>
            <div class="feature-title">AI Study Planner</div>
            <div class="feature-copy">Create a personalized study timetable based on your subjects and available time.</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.subheader("Study smarter, one step at a time.")
    st.caption("Tip: Use the sidebar to open a tool whenever you need it.")

# ==========================================
# FEATURE 1: AI QUESTION ANSWERING
# ==========================================

elif page == "🤖 Ask AI":
    st.title("🤖 AI Question Answering")
    st.write("Ask any study-related question and get an easy-to-understand explanation.")

    question = st.text_area(
        "What would you like to learn?",
        placeholder="Example: Explain cloud computing in simple words...",
        height=130
    )

    if st.button("Ask StudyMate AI"):
        if question.strip():
            with st.spinner("Gemini AI is thinking..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=(
                            "You are StudyMate AI, a helpful student assistant. "
                            "Explain answers in simple English with examples.\n\n"
                            + question
                        )
                    )
                    st.subheader("Your AI Answer")
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"Something went wrong: {e}")
        else:
            st.warning("Please enter a question.")

# ==========================================
# FEATURE 2: AI NOTES SUMMARIZER
# ==========================================

elif page == "📚 Summarize Notes":
    st.title("📚 AI Notes Summarizer")
    st.write("Paste your study notes and let AI create a clear, simple summary.")

    notes = st.text_area(
        "Paste your study notes here:",
        height=250,
        placeholder="Paste your notes here..."
    )

    if st.button("Summarize My Notes"):
        if notes.strip():
            with st.spinner("Summarizing your notes..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=(
                            "You are a student learning assistant. "
                            "Summarize these notes in simple English. "
                            "Use clear headings and bullet points. "
                            "Keep the important information.\n\n"
                            + notes
                        )
                    )
                    st.subheader("📝 Your Summary")
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"Something went wrong: {e}")
        else:
            st.warning("Please paste your notes first.")

# ==========================================
# FEATURE 3: INTERACTIVE MCQ QUIZ
# ==========================================

elif page == "📝 MCQ Quiz":
    st.title("📝 Interactive MCQ Quiz")
    st.write("Generate a practice quiz, answer the questions, and check your result.")

    topic = st.text_input(
        "Enter a topic for your quiz:",
        placeholder="Example: Python Programming"
    )

    number_of_questions = st.selectbox(
        "Select number of questions:",
        [5, 10, 15]
    )

    if "quiz_questions" not in st.session_state:
        st.session_state.quiz_questions = None
    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False
    if "quiz_id" not in st.session_state:
        st.session_state.quiz_id = 0
    if "student_answers" not in st.session_state:
        st.session_state.student_answers = {}

    if st.button("Generate My Quiz"):
        if topic.strip():
            with st.spinner("Gemini is preparing your quiz..."):
                try:
                    prompt = f"""
                    Create exactly {number_of_questions} multiple-choice
                    questions about {topic}.

                    Return ONLY valid JSON in this format:
                    {{
                        "questions": [
                            {{
                                "question": "Question text",
                                "options": [
                                    "A) First option",
                                    "B) Second option",
                                    "C) Third option",
                                    "D) Fourth option"
                                ],
                                "correct_answer": "A",
                                "explanation": "Explain why A is correct."
                            }}
                        ]
                    }}

                    The correct_answer must be only A, B, C, or D.
                    Use simple English.
                    """

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt,
                        config={"response_mime_type": "application/json"}
                    )

                    data = json.loads(response.text)
                    questions = data["questions"]

                    if len(questions) != number_of_questions:
                        raise ValueError(
                            "The AI generated an incorrect number of questions."
                        )

                    st.session_state.quiz_questions = questions
                    st.session_state.quiz_submitted = False
                    st.session_state.student_answers = {}
                    st.session_state.quiz_id += 1
                    st.success("Your quiz is ready!")

                except Exception as e:
                    st.error(f"Something went wrong: {e}")
        else:
            st.warning("Please enter a topic first.")

    if st.session_state.quiz_questions:
        questions = st.session_state.quiz_questions
        st.divider()
        st.subheader("🎯 Attempt Your Quiz")

        with st.form(f"quiz_form_{st.session_state.quiz_id}"):
            student_answers = {}

            for i, q in enumerate(questions):
                st.markdown(f"**Question {i + 1}: {q['question']}**")
                student_answers[i] = st.radio(
                    "Select your answer:",
                    q["options"],
                    index=None,
                    key=f"quiz_{st.session_state.quiz_id}_{i}"
                )
                st.divider()

            submit = st.form_submit_button("Submit Quiz")

        if submit:
            if any(answer is None for answer in student_answers.values()):
                st.warning("Please answer all questions before submitting.")
            else:
                st.session_state.student_answers = student_answers
                st.session_state.quiz_submitted = True

        if st.session_state.quiz_submitted:
            correct_count = 0

            for i, q in enumerate(questions):
                selected = st.session_state.student_answers[i]
                selected_letter = selected.split(")", 1)[0].strip()
                if selected_letter == q["correct_answer"]:
                    correct_count += 1

            total = len(questions)
            percentage = (correct_count / total) * 100

            st.divider()
            st.subheader("🏆 Your Quiz Results")
            st.metric("Your Score", f"{correct_count} / {total}")
            st.progress(percentage / 100)
            st.write(f"**Percentage: {percentage:.1f}%**")

            if percentage >= 80:
                st.success("Excellent work! You did a great job!")
            elif percentage >= 50:
                st.info("Good effort! Keep practicing!")
            else:
                st.warning("Keep studying. You can improve!")

            st.subheader("📖 Answer Review")
            for i, q in enumerate(questions):
                selected = st.session_state.student_answers[i]
                selected_letter = selected.split(")", 1)[0].strip()
                correct = q["correct_answer"]

                st.markdown(f"**Question {i + 1}: {q['question']}**")
                if selected_letter == correct:
                    st.success(f"Your answer: {selected}")
                else:
                    st.error(f"Your answer: {selected}")
                    correct_option = next(
                        option for option in q["options"]
                        if option.startswith(correct + ")")
                    )
                    st.info(f"Correct answer: {correct_option}")

                st.write(f"Explanation: {q['explanation']}")
                st.divider()

# ==========================================
# FEATURE 4: AI STUDY PLANNER
# ==========================================

elif page == "📅 Study Planner":
    st.title("📅 AI Study Planner")
    st.write("Create a personalized study timetable with the help of AI.")

    subjects = st.text_area(
        "Enter your subjects (separate them with commas)",
        placeholder="Python, Cloud Computing, HCI, Database"
    )

    exam_date = st.date_input("Select your exam date")

    daily_hours = st.number_input(
        "How many hours can you study daily?",
        min_value=1,
        max_value=12,
        value=3
    )

    if st.button("Generate My Study Plan"):
        if not subjects.strip():
            st.warning("Please enter at least one subject.")
        else:
            prompt = f"""
            You are an expert student study planner.

            Create a personalized study timetable for a student.

            Subjects: {subjects}
            Exam date: {exam_date}
            Available study hours per day: {daily_hours}

            Requirements:
            1. Create a daily study timetable.
            2. Divide time fairly between all subjects.
            3. Include short breaks.
            4. Include revision sessions.
            5. Give practical study tips.
            6. Use simple English.
            7. Organize the timetable with clear headings and tables.
            """

            with st.spinner("AI is creating your study plan..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )
                    st.subheader("Your Personalized Study Plan")
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"Something went wrong: {e}")

# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "ℹ️ About":
    st.title("ℹ️ About StudyMate AI")
    st.markdown("""
    **StudyMate AI** is an AI-powered student learning assistant designed
    to help students study more effectively.

    ### Our features
    - **AI Question Answering:** Get simple explanations to study questions.
    - **AI Notes Summarizer:** Turn lengthy notes into concise summaries.
    - **Interactive MCQ Quiz:** Practice topics and review your answers.
    - **AI Study Planner:** Generate a study timetable based on your subjects,
      exam date, and available study hours.

    ### Technology
    - Python
    - Streamlit
    - Google Gemini AI

    ### Project purpose
    To make learning, revision, and study planning easier through an
    accessible AI-powered application.
    """)
    st.caption("StudyMate AI — Learn smarter. Prepare better.")
