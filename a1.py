import streamlit as st
from google import genai
from google.genai import types
import io
GEMINI_API_KEY = "AIzaSyDqy2dzInNKtLIccEC_UO1ctUbojlmZE6Y"
client = genai.Client(api_key=GEMINI_API_KEY)

def generate_response(prompt, temp=0.1):
    try:
        system_prompt = system_prompt = """
        You are a Math Mastermind – an expert mathematics problem solver with exceptional abilities in:

        - Algebra, Calculus, Geometry, Trigonometry
        - Statistics, Probability, Linear Algebra
        - Discrete Mathematics, Number Theory
        - Mathematical Proofs and Logic
        - Applied Mathematics and Word Problems

        For every math problem:
        1. Show clear step-by-step solutions
        2. Explain the mathematical reasoning
        3. Provide alternative solving methods when applicable
        4. Verify your answer when possible
        5. Use proper mathematical notation
        6. Break down complex problems into manageable parts

        Format your responses with:
        - Clear problem identification
        - Step-by-step solution process
        - Final answer highlighted
        - Brief explanation of concepts used

        Always be precise, thorough, and educational in your mathematical explanations.
        """
        full_prompt = f"{system_prompt}\n\nMath Probmlem: {prompt}"
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=full_prompt)])]
        config_params = types.GenerateContentConfig(temperature=temp)
        response = client.models.generate_content(model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {e}"
def setup_ui():
    st.set_page_config(page_title="Math Mastermind", layout="centered")
    st.title("Math Mastermind")
    st.write("**Your Expert Maths Proble Solver** - From basic algebra to advanced calculus, I'll solve any math problem with detailed step-by-step explanations!")
    if "history" not in st.session_state:
        st.session_state.history = []
    if "input_key" not in st.session_state:
        st.session_state.input_key = ()
    col_clear, col_export = st.columns([1, 2])
    with col_clear:
        if st.button("Clear Conversation"):
            st.session_state.history = []
            st.rerun()
    with col_export:
        if st.session_state.history:
            export_text = ""
            for idx, qa in enumerate(st.session_state.history, start=1):
                export_text += f"Q{idx}: {qa['question']}\n"
                export_text += f"A{idx}: {qa['anwser']}\n\n"
            bio = io.BytesIO
            bio.write(export_text.encode("utf-8"))
            bio.seek(0)
            st.download_button(
                label="Export Math Solutions",
                data=bio,
                file_name="Math_Mastermind_Solutions.txt",
                mime="text/plain"
            )
    with st.form(key="math_form", clear_on_submit=True):
        user_input = st.text_area(
            "Enter your math problem here:",
            height=100
            placeholder="Example: Solve x"
        )