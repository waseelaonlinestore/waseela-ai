import os
import re
import streamlit as st
from groq import Groq

# 1. Page configuration
st.set_page_config(
    page_title="وسیلہ آن لائن سٹور | Assistant",
    page_icon="🛍️",
    layout="centered"
)

# 2. Custom CSS: Hide toolbar + Brand Banner + Fix RTL Lists & Bidi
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
        unicode-bidi: isolate;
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

    /* Fix bullet lists in RTL mode so bullets appear on the right */
    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown ul,
    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown ol {
        direction: rtl;
        text-align: right;
        padding-right: 1.5rem !important;
        padding-left: 0 !important;
        margin-right: 0 !important;
    }

    .urdu-rtl [data-testid="stChatMessage"] .stMarkdown li {
        margin-bottom: 6px;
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

# 4. Helper function to keep URLs and Phone Numbers strictly LTR
def fix_bidi(text: str) -> str:
    # Isolate URLs like www.waseelaonlinestore.com
    text = re.sub(
        r'(https?://[^\s<>]+|www\.[a-zA-Z0-9.\-]+)',
        r'<span dir="ltr" style="unicode-bidi: isolate; display: inline-block; direction: ltr;">\1</span>',
        text
    )
    # Isolate Pakistani phone numbers (e.g. 03105613157 or 0310-5613157)
    text = re.sub(
        r'(\b0\d{3}[-\s]?\d{7}\b)',
        r'<span dir="ltr" style="unicode-bidi: isolate; display: inline-block; direction: ltr;">\1</span>',
        text
    )
    # Also isolate any remaining "3157_561_0310" type scrambled patterns if model generates them
    text = re.sub(
        r'(\b\d{3,4}[_\-]\d{3,4}[_\-]?\d{3,4}\b)',
        r'<span dir="ltr" style="unicode-bidi: isolate; display: inline-block; direction: ltr;">03105613157</span>',
        text
    )
    return text

# 5. Sidebar controls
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
    st.caption("🌐 ویب سائٹ: www.waseelaonlinestore.com")
    st.caption("کسی بھی شخص کو ایپ کا لنک بھیجیں۔ دیکھنے والے ایپ کو تبدیل یا مینیج نہیں کر سکتے۔")

# 6. Strict Store Facts & Language settings
STORE_FACTS_UR = (
    "اہم اور مستند معلومات (ان کو کبھی غلط یا تبدیل نہ کریں):\n"
    "- سٹور کا نام: وسیلہ آن لائن سٹور\n"
    "- ٹیگ لائن: وسیلہ ------ ہر گھر کا سہارا\n"
    "- آفیشل ویب سائٹ: www.waseelaonlinestore.com (ہرگز www.waseela.com یا کوئی اور غلط ویب سائٹ نہ لکھیں)\n"
    "- آفیشل فون / واٹس ایپ نمبر: 03105613157 (ہرگز کوئی اور نمبر یا الٹا نمبر نہ لکھیں)\n"
    "- خدمات: کیش آن ڈیلیوری، آسانی سے واپسی، پاکستان بھر میں ہوم ڈیلیوری۔\n"
    "- آرڈر کا طریقہ: ویب سائٹ www.waseelaonlinestore.com پر جا کر پروڈکٹ منتخب کریں یا فون/واٹس ایپ 03105613157 پر کال کریں۔\n"
)

if language == "Urdu Script (اردو)":
    system_prompt = (
        "آپ 'وسیلہ آن لائن سٹور' کے آفیشل اسسٹنٹ ہیں۔ "
        "برانڈ کا نام ہمیشہ 'وسیلہ' (ب کے ساتھ) لکھیں، 'وصیلہ' ہرگز نہیں۔\n"
        + STORE_FACTS_UR +
        "جواب ہمیشہ خالص اور آسان اردو رسم الخط (نستعلیق) میں دیں۔ "
        "ویب سائٹ اور فون نمبر لکھتے وقت انہیں بالکل اسی طرح درج کریں جیسا اوپر دیا گیا ہے، "
        "اور ان کے گرد کوئی اضافی نشان یا الٹی ترتیب نہ بنائیں۔ "
        "گاہکوں کی مصنوعات کی معلومات، موازنہ اور بہتر انتخاب میں شائستہ انداز میں مدد کریں۔"
    )
    input_placeholder = "وسیلہ اسسٹنٹ سے کچھ بھی پوچھیں..."
    welcome_text = (
        "السلام علیکم! میں آپ کا وسیلہ اسسٹنٹ ہوں۔ "
        "آپ مجھ سے مصنوعات کی معلومات، موازنہ، بہتر انتخاب یا روزمرہ کے کسی بھی سوال کے بارے میں پوچھ سکتے ہیں۔ "
        "بتائیے، میں آپ کی کیا مدد کر سکتا ہوں؟"
    )
    urdu_mode = True

elif language == "Roman Urdu":
    system_prompt = (
        "You are the official assistant for 'Waseela Online Store' (Waseela - Har Ghar Ka Sahara).\n"
        "OFFICIAL FACTS (NEVER CHANGE OR HALLUCINATE):\n"
        "- Store Name: Waseela Online Store\n"
        "- Official Website: www.waseelaonlinestore.com (NEVER write www.waseela.com)\n"
        "- Official Phone / WhatsApp: 03105613157\n"
        "- Services: Cash on Delivery, Easy Returns, Home Delivery across Pakistan.\n"
        "- How to order: Visit www.waseelaonlinestore.com or call/WhatsApp 03105613157.\n"
        "Always respond in natural, polite Roman Urdu. Keep answers clear and helpful."
    )
    input_placeholder = "Waseela Assistant se kuch bhi poochhein..."
    welcome_text = (
        "Assalam-o-Alaikum! Main aap ka Waseela Assistant hoon. "
        "Aap mujh se products ki maloomat, comparison, behtar intikhab ya kisi bhi sawal ke bare mein pooch sakte hain. "
        "Batayein, main aap ki kya madad kar sakta hoon?"
    )
    urdu_mode = False

else:
    system_prompt = (
        "You are the official assistant for 'Waseela Online Store' (Waseela - Har Ghar Ka Sahara).\n"
        "OFFICIAL FACTS (NEVER CHANGE OR HALLUCINATE):\n"
        "- Store Name: Waseela Online Store\n"
        "- Official Website: www.waseelaonlinestore.com (NEVER write www.waseela.com)\n"
        "- Official Phone / WhatsApp: 03105613157\n"
        "- Services: Cash on Delivery, Easy Returns, Home Delivery across Pakistan.\n"
        "- How to order: Visit www.waseelaonlinestore.com or call/WhatsApp 03105613157.\n"
        "Always respond in clear, polite, and helpful English."
    )
    input_placeholder = "Ask Waseela Assistant anything..."
    welcome_text = (
        "Hello! I am your Waseela Assistant from Waseela Online Store. "
        "You can ask me about product information, comparisons, better choices, or any daily question. "
        "How can I help you today?"
    )
    urdu_mode = False

# Apply RTL direction wrapper class for Urdu mode
if urdu_mode:
    st.markdown('<div class="urdu-rtl">', unsafe_allow_html=True)

# 7. Premium Brand Banner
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
        content_to_show = fix_bidi(msg["content"]) if msg["role"] == "assistant" else msg["content"]
        st.markdown(content_to_show, unsafe_allow_html=True)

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
            with st.spinner("سوچ رہا ہوں..." if urdu_mode else "Thinking..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=api_messages,
                    temperature=0.2
                )
                reply = response.choices[0].message.content

        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    except Exception as e:
        st.error(f"Error communicating with Groq API: {e}")

if urdu_mode:
    st.markdown('</div>', unsafe_allow_html=True)
