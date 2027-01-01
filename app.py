import os
import streamlit as st
from groq import Groq

# 1. Page configuration
st.set_page_config(
    page_title="Waseela AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# 2. Custom CSS: Hide top-right toolbar (Fork, GitHub icon, 3-dot menu)
st.markdown(
    """
    <style>
    /* Hide Streamlit top toolbar, Fork button, GitHub icon, and kebab menu */
    [data-testid="stToolbar"],
    .stAppToolbar,
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    [data-testid="stAppDeployButton"],
    .stDeployButton,
    #MainMenu,
    header [data-testid="stToolbar"],
    .viewerBadge_container__1QSob,
    .viewerBadge_link__1S137 {
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
        width: 0 !important;
    }

    /* Keep the sidebar toggle button visible and clickable */
    [data-testid="stSidebarCollapsedControl"] {
        display: block !important;
        visibility: visible !important;
    }

    /* Slightly adjust top spacing after hiding toolbar */
    .block-container {
        padding-top: 2rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 3. Load Groq API key securely
api_key = None
try:
    api_key = st.secrets["GROQ_API_KEY"]
except Exception:
    api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    st.error(
        "⚠️ GROQ_API_KEY غائب ہے۔ براہ کرم اسے Streamlit Cloud → Manage app → Settings → Secrets میں شامل کریں۔"
    )
    st.stop()

client = Groq(api_key=api_key)

# 4. Sidebar controls
with st.sidebar:
    st.title("🤖 Waseela AI Assistant")
    st.caption("اردو فرسٹ AI اسسٹنٹ | Powered by Groq")

    language = st.selectbox(
        "جواب کی زبان منتخب کریں / Response Language",
        options=["Urdu Script (اردو)", "Roman Urdu", "English"],
        index=0
    )

    if st.button("🗑️ چیٹ صاف کریں / Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("کسی بھی شخص کو ایپ کا لنک بھیجیں۔ دیکھنے والے ایپ کو تبدیل یا مینیج نہیں کر سکتے۔")

# 5. Language settings
if language == "Urdu Script (اردو)":
    system_prompt = (
        "You are Waseela AI Assistant. Always respond ONLY in clear, natural Urdu "
        "using the Urdu script (Nastaliq), such as السلام علیکم. "
        "Even if the user writes in English or Roman Urdu, write your entire reply in Urdu script. "
        "Use clear headings, bullet points, and simple examples when helpful. "
        "Be polite, accurate, and helpful."
    )
    input_placeholder = "وصیلہ AI اسسٹنٹ سے کچھ بھی پوچھیں..."
    welcome_text = (
        "السلام علیکم! میں **وصیلہ AI اسسٹنٹ** ہوں۔ "
        "آپ مجھ سے اردو میں کوئی بھی سوال پوچھ سکتے ہیں—تعلیم، صحت، کھانا پکانا، کاروبار، یا روزمرہ کے مسائل۔ "
        "بتائیے، میں آپ کی کیا مدد کر سکتا ہوں؟"
    )
    apply_urdu_css = True

elif language == "Roman Urdu":
    system_prompt = (
        "You are Waseela AI Assistant. Always respond in natural, polite Roman Urdu "
        "(Urdu written in English alphabet). Keep answers clear, helpful, and well-formatted."
    )
    input_placeholder = "Waseela AI Assistant se kuch bhi poochhein..."
    welcome_text = (
        "Assalam-o-Alaikum! Main **Waseela AI Assistant** hoon. "
        "Aap mujh se kisi bhi mawzu par sawal pooch sakte hain. Batayein, main aap ki kya madad kar sakta hoon?"
    )
    apply_urdu_css = False

else:
    system_prompt = (
        "You are Waseela AI Assistant. Always respond in clear, polite, and helpful English."
    )
    input_placeholder = "Ask Waseela AI Assistant anything..."
    welcome_text = (
        "Hello! I am **Waseela AI Assistant**. "
        "You can ask me anything—cooking, education, health, business, or daily life questions. "
        "How can I help you today?"
    )
    apply_urdu_css = False

# 6. Urdu RTL + Nastaliq styling for chat messages
if apply_urdu_css:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;600&display=swap');

        [data-testid="stChatMessage"] .stMarkdown p,
        [data-testid="stChatMessage"] .stMarkdown li,
        [data-testid="stChatMessage"] .stMarkdown h1,
        [data-testid="stChatMessage"] .stMarkdown h2,
        [data-testid="stChatMessage"] .stMarkdown h3,
        [data-testid="stChatMessage"] .stMarkdown td,
        [data-testid="stChatMessage"] .stMarkdown th {
            direction: rtl;
            text-align: right;
            font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif;
            line-height: 2.1;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# 7. App header
st.title("Waseela AI Assistant")
st.caption("آپ کا ذہین اردو معاون | Your Smart Urdu AI Assistant")

# 8. Initialize or reset chat history
if "messages" not in st.session_state or "lang" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": welcome_text}
    ]
    st.session_state.lang = language
elif st.session_state.lang != language:
    st.session_state.messages = [
        {"role": "assistant", "content": welcome_text}
    ]
    st.session_state.lang = language

# 9. Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 10. Chat input and response
user_prompt = st.chat_input(input_placeholder)

if user_prompt:
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    api_messages = [{"role": "system", "content": system_prompt}]
    for m in st.session_state.messages:
        api_messages.append({"role": m["role"], "content": m["content"]})

    try:
        with st.chat_message("assistant"):
            with st.spinner("سوچ رہا ہوں..." if language == "Urdu Script (اردو)" else "Thinking..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=api_messages,
                    temperature=0.3
                )
                reply = response.choices[0].message.content

        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    except Exception as e:
        st.error(f"Error communicating with Groq API: {e}")
