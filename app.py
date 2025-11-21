import streamlit as st
import openai
import os

# ---------------------- BRANDING -----------------------
st.set_page_config(
    page_title="Madison AI Tool",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
# **Madison AI Assistant**
Your personal AI-powered analytics agent — now simplified for everyone.
""")

st.write("Upload text, enter prompts, and get clean, actionable insights instantly.")

# ---------------------- INPUTS -----------------------
st.subheader("Input Text")

user_text = st.text_area("Paste your text data here:", height=200)

analysis_type = st.selectbox(
    "Choose what you want Madison to do:",
    [
        "Summarize",
        "Sentiment Analysis",
        "Generate Insights",
        "Classify",
        "Rewrite Professionally",
        "Custom Analysis"
    ]
)

custom_prompt = st.text_input("Optional: Enter a custom instruction")

st.markdown("---")

# ---------------------- PROCESS -----------------------
openai.api_key = os.getenv("OPENAI_API_KEY")

def run_madison_logic(text, task, custom=None):
    prompt = f"""
    You are Madison, an AI analysis agent.

    TASK: {task}
    INPUT: {text}

    If custom instruction exists, follow it:
    CUSTOM: {custom}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"]

# ---------------------- BUTTON ------------------------
if st.button("Run Madison"):
    if user_text.strip() == "":
        st.error("Please paste some text.")
    else:
        with st.spinner("Processing…"):
            output = run_madison_logic(
                user_text,
                analysis_type,
                custom_prompt
            )
        st.success("Done!")
        st.subheader("Results")
        st.write(output)

# ---------------------- FOOTER ------------------------
st.markdown("""
<div style='text-align:center; color:gray; margin-top:40px'>
Built by <b>Koundinya Seshabhattar</b> | Powered by Madison Framework
</div>
""", unsafe_allow_html=True)
