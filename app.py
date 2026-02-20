import streamlit as st
import google.generativeai as genai

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="AI Debate Fallacy Detector",
    page_icon="🧠",
    layout="wide"
)

# ----------------------------
# ANIMATIONS (NO BG CHANGE)
# ----------------------------
st.markdown("""
<style>
button {
    border-radius: 10px !important;
    transition: all 0.3s ease-in-out !important;
}
button:hover {
    transform: scale(1.05);
    box-shadow: 0px 0px 12px rgba(255, 0, 0, 0.6);
}
.fade-in {
    animation: fadeIn 0.8s ease-in;
}
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# LOAD GEMINI
# ----------------------------
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    st.error("Add GEMINI_API_KEY in Streamlit Cloud → Settings → Secrets")
    st.stop()

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("models/gemini-2.5-flash")

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<h1 class='fade-in'>🧠 AI Debate Fallacy Detector</h1>", unsafe_allow_html=True)
st.markdown("Analyze arguments and detect logical fallacies in real time.")

# ----------------------------
# INPUT SECTION
# ----------------------------
col1, col2 = st.columns([1, 1.6])

with col1:
    debate_context = st.selectbox(
        "Debate Context",
        ["Political Debate", "Academic Discussion", "Social Media Argument", "Casual Conversation"]
    )

    argument_text = st.text_area(
        "Paste Argument",
        height=200,
        placeholder="Enter the argument you want analyzed..."
    )

    detect_bias = st.checkbox("Detect Emotional / Cognitive Bias")
    suggest_improvement = st.checkbox("Suggest Improved Version")
    generate_btn = st.button("🔍 Analyze Argument")

# ----------------------------
# GENERATION
# ----------------------------
if generate_btn:

    if not argument_text:
        st.warning("Please enter an argument to analyze.")
        st.stop()

    with st.spinner("Analyzing argument..."):

        prompt = f"""
You are a critical thinking expert.

Analyze the following argument:

Context: {debate_context}

Argument:
{argument_text}

Detect logical fallacies such as:
- Strawman
- Ad Hominem
- Slippery Slope
- False Dilemma
- Circular Reasoning
- Hasty Generalization
- Appeal to Emotion

Bias Detection Enabled: {detect_bias}
Improvement Suggestion Enabled: {suggest_improvement}

Structure EXACTLY like this:

FALLACY DETECTED:
(List each fallacy found)

EXPLANATION:
(Why it is a fallacy)

ARGUMENT STRENGTH SCORE (0-100):

BIAS ANALYSIS:
(Only if enabled)

IMPROVED ARGUMENT VERSION:
(Only if enabled)

COUNTER-ARGUMENT SUGGESTION:

DEBATE IMPROVEMENT TIPS:
"""

        response = model.generate_content(prompt)
        analysis = response.text

    with col2:
        st.markdown("<div class='fade-in'>", unsafe_allow_html=True)

        st.subheader("📊 Fallacy Analysis Report")
        st.markdown(analysis)

        strength_score = min(len(argument_text) * 2, 100)
        st.subheader("📈 Logical Strength Indicator")
        st.progress(strength_score)

        st.download_button(
            "⬇ Download Analysis Report",
            analysis,
            file_name="debate_analysis.txt",
            mime="text/plain"
        )

        if st.button("🔄 Reanalyze"):
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)