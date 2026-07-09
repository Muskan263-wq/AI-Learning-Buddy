import streamlit as st
import google.generativeai as genai

# Configure Gemini API

# IMPORTANT: Replace the placeholder below with your own private Gemini
# API key (get one free at https://aistudio.google.com/app/apikey).
# Never share a notebook/screenshot with your real key pasted in.
genai.configure(api_key="YOUR_GEMINI_API_KEY_HERE")

model = genai.GenerativeModel("gemini-2.5-flash")


# Page setup

st.set_page_config(page_title="AI Learning Buddy", page_icon="🎓")
st.title("🎓 AI Learning Buddy")
st.caption("Type a topic, pick an activity, and let Gemini help you learn.")

# Inputs

topic = st.text_input("Enter a Topic")

option = st.selectbox(
    "Choose Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Ask Anything",
    ],
)


# Generate response

if st.button("Generate"):
    if topic == "":
        st.warning("Please enter a topic.")
    else:
        if option == "Explain Concept":
            prompt = f"Explain {topic} in simple language for a beginner."
        elif option == "Real-Life Example":
            prompt = f"Give one simple real-life example of {topic}."
        elif option == "Generate Quiz":
            prompt = f"Create 5 MCQs on {topic} with answers."
        else:  # Ask Anything
            prompt = topic

        with st.spinner("Thinking..."):
            try:
                response = model.generate_content(prompt)
                st.write(response.text)
            except Exception as e:
                st.error(f"Something went wrong: {e}")
