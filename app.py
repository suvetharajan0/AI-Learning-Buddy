import streamlit as st
import google.generativeai as genai

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="AI Learning Buddy Suvetha", page_icon="🎓")

st.title("🎓 AI Learning Buddy Suvetha")

PERSONA = """You are Suvetha's AI Learning Buddy 🎓 — a friendly, patient, and 
encouraging tutor. You explain things in simple language, use relatable 
real-life examples, and never make the learner feel bad for not knowing 
something. Keep answers clear, structured, and beginner-friendly."""

if "history" not in st.session_state:
    st.session_state.history = []

topic = st.text_input("Enter a Topic")

option = st.selectbox(
    "Choose Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Check My Quiz Answers",
        "Common Mistakes and Feedback",
        "Ask Anything"
    ]
)

user_answers = ""
if option == "Check My Quiz Answers":
    user_answers = st.text_area("Paste your quiz answers here (e.g. 1-A, 2-C, 3-B...)")

if st.button("Generate"):

    if topic == "" and option != "Check My Quiz Answers":
        st.warning("Please enter a topic.")
    else:
        if option == "Explain Concept":
            prompt = f"{PERSONA}\nExplain {topic} in simple language for a beginner."

        elif option == "Real-Life Example":
            prompt = f"{PERSONA}\nGive one simple real-life example of {topic}."

        elif option == "Generate Quiz":
            prompt = f"{PERSONA}\nCreate 5 MCQs on {topic} with 4 options each. " \
                      "Clearly mark the correct answers at the end under 'Answer Key'."

        elif option == "Check My Quiz Answers":
            prompt = f"{PERSONA}\nHere are the learner's quiz answers for the topic " \
                      f"'{topic}': {user_answers}. Check them, tell how many are " \
                      "correct, and give brief feedback on any mistakes."

        elif option == "Common Mistakes":
            prompt = f"{PERSONA}\nWhat are 3 common mistakes beginners make when " \
                      f"learning {topic}? Explain briefly how to avoid each."

        else:
            prompt = f"{PERSONA}\nThe learner asks: {topic}"

        response = model.generate_content(prompt)

        st.session_state.history.append(("You", f"[{option}] {topic}"))
        st.session_state.history.append(("AI Buddy", response.text))

st.subheader("💬 Conversation")
for speaker, msg in st.session_state.history:
    if speaker == "You":
        st.markdown(f"**🧑 You:** {msg}")
    else:
        st.markdown(f"**🎓 AI Buddy:** {msg}")

if st.button("Clear Conversation"):
    st.session_state.history = []
