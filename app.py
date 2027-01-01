import os
import streamlit as st
from groq import Groq

# 1. Page configuration
st.set_page_config(
    page_title="وسیلہ آن لائن سٹور | AI Assistant",
    page_icon="🛍️",
    layout="centered"
)

# 2. Custom CSS: Hide top-right toolbar + Premium Urdu Brand Identity + RTL Chat
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;600;700&display=swap');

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

    /* Keep sidebar toggle visible */
    [data-testid="stSidebarCollapsedControl"] {
        display: block !important;
        visibility: visible !important;
    }

    /* App spacing */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 5rem !important;
        max-width: 760px;
    }

    /* Premium Green & Gold Brand Banner */
    .waseela-banner {
        background: linear-gradient(135deg, #0d4f34 0%, #16653f 100%);
        border-radius: 18px;
        padding: 22px 16px 20px 16px;
        text-align: center;
        box-shadow: 0 8px 24px rgba(13, 79, 52, 0.25);
        border: 1px solid rgba(245, 208, 97, 0.35);
        margin-bottom: 18px;
        direction: rtl;
    }

    .waseela-title {
        font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif;
        color: #ffffff;
        font-size: 1.75rem;
        font-weight: 700;
        line-height: 2.1;
        margin: 0 0 4px 0;
    }

    .waseela-tagline {
        font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif;
        color: #f5d061;
        font-size: 1.15rem;
        font-weight: 600;
        line-height: 2.0;
        margin: 0 0 8px 0;
    }

    .waseela-phone {
        direction: ltr;
        font-family: 'Segoe UI', Tahoma, sans-serif;
        color: #ffffff;
        font-size: 1.05rem;
        font-weight: 700;
        letter-spacing: 0.5px;
        margin: 4px 0 8px 0;
    }

    .waseela-sub {
        font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif;
        color: #d8f3dc;
        font-size: 0.95rem;
        line-height: 1.9;
        margin: 0;
    }

    /* Chat message styling */
    [data-testid="stChatMessage"] .stMarkdown p,
    [data-testid="stChatMessage"] .stMarkdown li,
    [data-testid="stChatMessage"] .stMarkdown h1,
    [data-testid="stChatMessage"] .stMarkdown h2,
    [data-testid="stChatMessage"] .stMarkdown h3,
    [data-testid="stChatMessage"] .stMarkdown td,
    [data-testid="stChatMessage"] .stMarkdown th {
        font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif;
        line-height: 2.15;
    }

    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown p,
    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown li,
    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown h1,
    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown h2,
    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown h3,
    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown td,
    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown th {
        direction: rtl;
        text-align: right;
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
    st.markdown(
        """
        <div style="direction: rtl; text-align: center; padding: 6px 0;">
            <h3 style="font-family: 'Noto Nastaliq Urdu', sans-serif; color: #16653f; margin-bottom: 2px;">
                وسیلہ آن لائن سٹور
            </h3>
            <p style="font-family: 'Noto Nastaliq Urdu', sans-serif; color: #b58500; font-size: 0.95rem; margin-top: 0;">
                ہر گھر کا سہارا
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.divider()

    language = st.selectbox(
        "جواب کی زبان / Response Language",
        options=["Urdu Script (اردو)", "Roman Urdu", "English"],
        index=0
    )

    if st.button("🗑️ چیٹ صاف کریں / Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("📞 ہیلپ لائن: 03105613157")
    st.caption("کسی بھی شخص کو ایپ کا لنک بھیجیں۔ دیکھنے والے ایپ کو تبدیل یا مینیج نہیں کر سکتے۔")

# 5. Language settings
if language == "Urdu Script (اردو)":
    system_prompt = (
        "You are Waseela AI Assistant for 'Waseela Online Store' (وسیلہ آن لائن سٹور - ہر گھر کا سہارا، ہیلپ لائن: 03105613157). "
        "Always spell the brand name as 'وسیلہ' (with ب, never پ). "
        "Always respond ONLY in clear, natural Urdu using the Urdu script (Nastaliq). "
        "Even if the user writes in English or Roman Urdu, write your entire reply in Urdu script. "
        "Help customers with product information, comparisons, better choices, and daily life questions politely and accurately."
    )
    input_placeholder = "وسیلہ AI اسسٹنٹ سے کچھ بھی پوچھیں..."
    welcome_text = (
        "السلام علیکم! میں **وسیلہ AI اسسٹنٹ** ہوں۔ "
        "آپ مجھ سے مصنوعات کی معلومات، موازنہ، بہتر انتخاب یا روزمرہ کے کسی بھی سوال کے بارے میں پوچھ سکتے ہیں۔ "
        "بتائیے، میں آپ کی کیا مدد کر سکتا ہوں؟"
    )
    urdu_mode = True

elif language == "Roman Urdu":
    system_prompt = (
        "You are Waseela AI Assistant for 'Waseela Online Store' (Waseela - Har Ghar Ka Sahara, Helpline: 03105613157). "
        "Always spell the brand name as 'Waseela'. "
        "Always respond in natural, polite Roman Urdu (Urdu written in English alphabet). Keep answers clear and helpful."
    )
    input_placeholder = "Waseela AI Assistant se kuch bhi poochhein..."
    welcome_text = (
        "Assalam-o-Alaikum! Main **Waseela AI Assistant** hoon (Waseela Online Store - Har Ghar Ka Sahara). "
        "Aap mujh se products ki maloomat, comparison, behtar intikhab ya kisi bhi sawal ke bare mein pooch sakte hain. "
        "Batayein, main aap ki kya madad kar sakta hoon?"
    )
    urdu_mode = False

else:
    system_prompt = (
        "You are Waseela AI Assistant for 'Waseela Online Store' (Waseela - Har Ghar Ka Sahara, Helpline: 03105613157). "
        "Always respond in clear, polite, and helpful English. Help with products information, comparison, and better choices."
    )
    input_placeholder = "Ask Waseela AI Assistant anything..."
    welcome_text = (
        "Hello! I am **Waseela AI Assistant** from **Waseela Online Store**. "
        "You can ask me about product information, comparisons, better choices, or any daily question. "
        "How can I help you today?"
    )
    urdu_mode = False

# Apply RTL direction wrapper class for Urdu mode
if urdu_mode:
    st.markdown('<div class="urdu-rtl">', unsafe_allow_html=True)

# 6. Premium Brand Banner
st.markdown(
    """
    <div class="waseela-banner">
        <div class="waseela-title">وسیلہ آن لائن سٹور</div>
        <div class="waseela-tagline">وسیلہ ------ ہر گھر کا سہارا</div>
        <div class="waseela-phone">03105613157</div>
        <div class="waseela-sub">مصنوعات کی معلومات • موازنہ • بہتر انتخاب</div>
    </div>
    """,
    unsafe_allow_html=True
)

# 7. Initialize or reset chat history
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

# 8. Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 9. Chat input and response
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
            with st.spinner("سوچ رہا ہوں..." if urdu_mode else "Thinking..."):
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

if urdu_mode:
    st.markdown('</div>', unsafe_allow_html=True)
