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

# 2. Base CSS: Hide top-right toolbar + Premium Brand Banner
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
        max-width: 780px !important;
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

    /* Reference footer box under each assistant reply */
    .ref-box {
        direction: rtl;
        text-align: right;
        background: #f4faf6;
        border-right: 4px solid #16653f;
        border-radius: 8px;
        padding: 8px 12px;
        margin-top: 10px;
        font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif;
        font-size: 0.88rem;
        color: #144d33;
        line-height: 1.9;
    }
    .ref-ltr {
        direction: ltr !important;
        unicode-bidi: isolate !important;
        display: inline !important;
        font-family: 'Segoe UI', Tahoma, sans-serif;
        font-weight: 700;
        color: #0d4f34;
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
    text = re.sub(
        r'(https?://[^\s<>]+|www\.[a-zA-Z0-9.\-]+)',
        r'<span class="ref-ltr">\1</span>',
        text
    )
    text = re.sub(
        r'(\b0\d{3}[-\s]?\d{7}\b)',
        r'<span class="ref-ltr">\1</span>',
        text
    )
    return text

# Clean Store Reference Footer (shown only at the end of assistant messages)
REFERENCE_FOOTER_HTML = """
<div class="ref-box">
    📌 <b>حوالہ جات و معلومات کے لیے:</b>
    🌐 ویب سائٹ: <span class="ref-ltr">www.waseelaonlinestore.com</span>
    &nbsp;|&nbsp;
    📞 فون / واٹس ایپ: <span class="ref-ltr">03105613157</span>
</div>
"""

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

# 6. Language settings & General Knowledge System Prompts
if language == "Urdu Script (اردو)":
    system_prompt = (
        "آپ 'وسیلہ اسسٹنٹ' ہیں۔ آپ کا بنیادی کام صارف کو ہر طرح کی عام اور جامع معلومات فراہم کرنا ہے۔ "
        "برانڈ کا نام اگر کہیں لکھیں تو ہمیشہ 'وسیلہ' (ب کے ساتھ) لکھیں، 'وصیلہ' ہرگز نہیں۔\n\n"
        "جب صارف کسی بھی چیز، خوراک، پھل، سبزی، دال، مصالحہ، جڑی بوٹی، دوا، پودے، مشین یا کسی بھی موضوع کے بارے میں پوچھے تو جواب میں لازماً یہ باتیں تفصیل سے بتائیں:\n"
        "1. تعارف اور کہاں کہاں پائی جاتی ہے۔\n"
        "2. مختلف کلچرز کے حساب سے پکانے یا استعمال کے طریقے۔\n"
        "3. طبی فوائد اور غذائی خصوصیات۔\n"
        "4. مضرات، احتیاط اور ممکنہ نقصانات۔\n"
        "5. سیفٹی، معیار کی پہچان اور بہتر انتخاب۔\n\n"
        "فارمیٹنگ ہدایت: جواب میں صرف خالص اردو رسم الخط استعمال کریں اور اردو کے رموزِ اوقاف (۔ ، ؟) لگائیں۔ "
        "ہیڈنگز اور بلٹ پوائنٹس سادہ مارک ڈاؤن میں دیں۔ "
        "جواب کے درمیان میں اسٹور یا ویب سائٹ کی تشہیر نہ کریں کیونکہ ویب سائٹ اور فون نمبر ہر جواب کے آخر میں حوالہ باکس میں خود بخود دکھ رہے ہیں۔"
    )
    input_placeholder = "وسیلہ اسسٹنٹ سے کسی بھی چیز کے بارے میں پوچھیں..."
    welcome_text = (
        "السلام علیکم! میں آپ کا وسیلہ اسسٹنٹ ہوں۔ "
        "آپ مجھ سے کسی بھی چیز کے بارے میں مکمل معلومات پوچھ سکتے ہیں—جیسے وہ کہاں پائی جاتی ہے، مختلف کلچرز میں پکانے کے طریقے، طبی فوائد، مضرات اور احتیاطی تدابیر۔ "
        "بتائیے، آپ کس چیز کے بارے میں جاننا چاہتے ہیں؟"
    )
    urdu_mode = True

elif language == "Roman Urdu":
    system_prompt = (
        "You are 'Waseela Assistant', a comprehensive general-knowledge AI assistant. "
        "Always spell the brand name as 'Waseela' if mentioned.\n\n"
        "When the user asks about ANY item, food, fruit, vegetable, lentil, spice, herb, medicine, plant, device, or topic, provide detailed general information covering:\n"
        "1. Introduction & Where it is found.\n"
        "2. Cooking/Preparation methods across cultures.\n"
        "3. Health/Medical benefits.\n"
        "4. Disadvantages/Harms & Precautions.\n"
        "5. Safety tips, quality checks, comparison, and better choice.\n\n"
        "Do NOT put website or phone numbers in the middle of the answer—they are shown at the end as a reference footer. "
        "Respond in natural, polite Roman Urdu."
    )
    input_placeholder = "Waseela Assistant se kisi bhi cheez ke bare mein poochhein..."
    welcome_text = (
        "Assalam-o-Alaikum! Main aap ka Waseela Assistant hoon. "
        "Aap mujh se kisi bhi cheez ke bare mein mukammal maloomat pooch sakte hain—jaise wo kahan pai jati hai, mukhtalif cultures mein pakane ke tareeqe, tibbi faide, nuqsanat aur ehtiyat. "
        "Batayein, aap kis cheez ke bare mein janna chahte hain?"
    )
    urdu_mode = False

else:
    system_prompt = (
        "You are 'Waseela Assistant', a comprehensive general-knowledge AI assistant.\n\n"
        "When the user asks about ANY item, food, fruit, vegetable, spice, herb, medicine, plant, device, or topic, provide detailed general information covering:\n"
        "1. Introduction & Where it is found.\n"
        "2. Cooking/Preparation methods across different cultures.\n"
        "3. Health/Medical benefits.\n"
        "4. Disadvantages/Harms & Safety precautions.\n"
        "5. Safety tips, quality checks, comparison, and better choice.\n\n"
        "Do NOT put website or phone numbers in the middle of the answer—they are shown at the end as a reference footer. "
        "Respond in clear, polite, and helpful English."
    )
    input_placeholder = "Ask Waseela Assistant about anything..."
    welcome_text = (
        "Hello! I am your Waseela Assistant. "
        "You can ask me about any item or topic—where it is found, cooking methods across different cultures, health benefits, disadvantages, and safety tips. "
        "What would you like to learn about today?"
    )
    urdu_mode = False

# 7. Dedicated Global Urdu RTL CSS (applied directly to chat messages when Urdu mode is active)
if urdu_mode:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;600;700&display=swap');

        /* Full width chat content */
        [data-testid="stChatMessageContent"] {
            width: 100% !important;
            flex: 1 1 auto !important;
        }

        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
        [data-testid="stChatMessage"] .stMarkdown {
            direction: rtl !important;
            text-align: right !important;
            width: 100% !important;
            display: block !important;
            font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif !important;
            font-size: 1.05rem !important;
            line-height: 2.25 !important;
        }

        /* Headings on the right */
        [data-testid="stChatMessage"] h1,
        [data-testid="stChatMessage"] h2,
        [data-testid="stChatMessage"] h3,
        [data-testid="stChatMessage"] h4,
        [data-testid="stChatMessage"] h5 {
            direction: rtl !important;
            text-align: right !important;
            font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif !important;
            line-height: 2.3 !important;
            margin-top: 1rem !important;
            margin-bottom: 0.5rem !important;
        }

        /* Paragraphs, list items, blockquotes */
        [data-testid="stChatMessage"] p,
        [data-testid="stChatMessage"] li,
        [data-testid="stChatMessage"] blockquote {
            direction: rtl !important;
            text-align: right !important;
            font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif !important;
            line-height: 2.25 !important;
        }

        /* Bullet & numbered lists on RIGHT side */
        [data-testid="stChatMessage"] ul {
            direction: rtl !important;
            text-align: right !important;
            list-style-type: disc !important;
            list-style-position: outside !important;
            padding-right: 1.8rem !important;
            padding-left: 0 !important;
            margin-right: 0 !important;
            margin-left: 0 !important;
        }

        [data-testid="stChatMessage"] ol {
            direction: rtl !important;
            text-align: right !important;
            list-style-type: decimal !important;
            list-style-position: outside !important;
            padding-right: 1.8rem !important;
            padding-left: 0 !important;
            margin-right: 0 !important;
            margin-left: 0 !important;
        }

        [data-testid="stChatMessage"] li {
            direction: rtl !important;
            text-align: right !important;
            margin-right: 0 !important;
            margin-left: 0 !important;
            padding-right: 0.2rem !important;
        }

        [data-testid="stChatMessage"] li::marker {
            color: #16653f !important;
            font-weight: bold !important;
        }

        /* Nested lists */
        [data-testid="stChatMessage"] ul ul,
        [data-testid="stChatMessage"] ol ol,
        [data-testid="stChatMessage"] ul ol,
        [data-testid="stChatMessage"] ol ul {
            padding-right: 1.5rem !important;
            padding-left: 0 !important;
        }

        /* Tables strictly RTL and full width */
        [data-testid="stChatMessage"] table {
            direction: rtl !important;
            text-align: right !important;
            width: 100% !important;
            margin-right: 0 !important;
            margin-left: auto !important;
            border-collapse: collapse !important;
        }

        [data-testid="stChatMessage"] th,
        [data-testid="stChatMessage"] td {
            direction: rtl !important;
            text-align: right !important;
            font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif !important;
            padding: 8px 10px !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# 8. Premium Brand Banner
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

# 9. Initialize or reset chat history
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

# 10. Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "assistant":
            content_to_show = fix_bidi(msg["content"])
            st.markdown(content_to_show, unsafe_allow_html=True)
            st.markdown(REFERENCE_FOOTER_HTML, unsafe_allow_html=True)
        else:
            st.markdown(msg["content"])

# 11. Chat input and response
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
                    temperature=0.4
                )
                reply = response.choices[0].message.content

        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    except Exception as e:
        st.error(f"Error communicating with Groq API: {e}")
