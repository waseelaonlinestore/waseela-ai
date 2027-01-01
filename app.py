
import os
import streamlit as st
from groq import Groq

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="وسیلہ آن لائن سٹور | ہر گھر کا سہارا",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. PREMIUM 3D BRAND DESIGN
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;600;700&family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --green: #075438;
    --dark-green: #043523;
    --gold: #e8c477;
    --light-gold: #fff0c9;
}

/* Main background */
.stApp {
    background:
        radial-gradient(circle at 10% 5%, #dcefe3 0%, transparent 32%),
        linear-gradient(135deg, #f5f8f5, #e7efe9);
    font-family: 'Inter', sans-serif;
}

/* Hide Streamlit toolbar */
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
[data-testid="stAppDeployButton"],
.stDeployButton,
#MainMenu,
footer {
    display: none !important;
}

/* Preserve sidebar control */
[data-testid="stSidebarCollapsedControl"] {
    display: block !important;
    visibility: visible !important;
}

/* Main content */
.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #073e2b, #0b6243);
}

section[data-testid="stSidebar"] * {
    color: white;
}

/* Main brand panel */
.brand-hero {
    direction: rtl;
    text-align: center;
    padding: 40px 20px;
    margin: 12px 0 28px 0;
    border-radius: 27px;
    background: linear-gradient(145deg, #14754e, #06402b 75%);
    border: 1px solid rgba(255,255,255,0.2);
    box-shadow:
        0 10px 0 #032f20,
        0 22px 40px rgba(0,45,30,0.25),
        inset 0 2px 10px rgba(255,255,255,0.20);
}

.brand-title {
    font-family: 'Noto Nastaliq Urdu', serif;
    font-size: clamp(30px, 5vw, 49px);
    font-weight: 700;
    color: white;
    text-shadow: 2px 5px 6px rgba(0,0,0,0.35);
    margin-bottom: 15px;
}

.brand-slogan {
    font-family: 'Noto Nastaliq Urdu', serif;
    font-size: clamp(21px, 3vw, 31px);
    font-weight: 700;
    color: #ffe3a0;
    text-shadow: 1px 3px 5px rgba(0,0,0,0.4);
    margin-bottom: 20px;
}

.brand-contact {
    display: inline-block;
    direction: ltr;
    font-family: 'Inter', sans-serif;
    font-size: 19px;
    font-weight: 800;
    color: #154b32;
    background: linear-gradient(145deg, #fff4d7, #e8c477);
    padding: 11px 28px;
    border-radius: 14px;
    box-shadow:
        0 5px 0 #a78035,
        0 9px 18px rgba(0,0,0,0.25);
}

/* Intro panel */
.intro-panel {
    direction: rtl;
    text-align: center;
    background: linear-gradient(145deg, #ffffff, #eaf2ec);
    padding: 25px;
    border-radius: 21px;
    border: 1px solid #d6e5d9;
    box-shadow:
        0 7px 0 #d3e1d6,
        0 13px 25px rgba(20,70,45,0.10);
    margin-bottom: 25px;
}

.intro-panel h2 {
    font-family: 'Noto Nastaliq Urdu', serif;
    color: #10583d;
    font-size: 25px;
    line-height: 2;
}

.intro-panel p {
    font-family: 'Noto Nastaliq Urdu', serif;
    color: #405748;
    font-size: 16px;
    line-height: 2.3;
}

/* Feature cards */
.feature-card {
    direction: rtl;
    text-align: center;
    background: linear-gradient(145deg, #ffffff, #e8f1eb);
    border: 1px solid #d4e4d8;
    border-radius: 18px;
    padding: 22px 10px;
    min-height: 145px;
    box-shadow:
        0 7px 0 #cfdfd3,
        0 12px 20px rgba(0,0,0,0.08);
    transition: all 0.25s ease;
    margin-bottom: 20px;
}

.feature-card:hover {
    transform: translateY(-5px);
    box-shadow:
        0 11px 0 #c5d9ca,
        0 18px 25px rgba(0,0,0,0.13);
}

.feature-icon {
    font-size: 30px;
    margin-bottom: 10px;
}

.feature-title {
    font-family: 'Noto Nastaliq Urdu', serif;
    font-size: 17px;
    font-weight: 700;
    color: #14583c;
}

.feature-description {
    font-family: 'Noto Nastaliq Urdu', serif;
    font-size: 12px;
    color: #597363;
    margin-top: 8px;
}

/* Search box */
div[data-testid="stChatInput"] {
    border-radius: 17px !important;
    border: 2px solid #b7d2bf !important;
    background: #ffffff !important;
    box-shadow:
        0 5px 0 #d0e0d4,
        0 9px 20px rgba(0,0,0,0.09) !important;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: linear-gradient(145deg, #ffffff, #f0f5f1);
    border: 1px solid #dbe8de;
    border-radius: 18px;
    padding: 14px;
    box-shadow: 0 5px 12px rgba(0,0,0,0.05);
    margin-bottom: 12px;
}

/* Urdu text */
.urdu-text {
    direction: rtl;
    text-align: right;
    font-family: 'Noto Nastaliq Urdu', serif;
    line-height: 2.3;
}

/* Buttons */
.stButton > button {
    border: none !important;
    border-radius: 13px !important;
    background: linear-gradient(145deg, #21845d, #075035) !important;
    color: white !important;
    font-weight: 800 !important;
    box-shadow:
        0 5px 0 #043b28,
        0 8px 15px rgba(0,0,0,0.15) !important;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
}

/* Footer */
.brand-footer {
    text-align: center;
    direction: rtl;
    padding: 20px;
    margin-top: 35px;
    color: #42644f;
    font-family: 'Noto Nastaliq Urdu', serif;
    font-size: 14px;
    line-height: 2.2;
    border-top: 1px solid #cbdccf;
}

/* Mobile */
@media (max-width: 640px) {
    .brand-hero {
        padding: 28px 12px;
    }

    .intro-panel {
        padding: 17px 10px;
    }

    .feature-card {
        min-height: 125px;
    }
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. GROQ API CONNECTION
# ==========================================

api_key = None

try:
    api_key = st.secrets.get("GROQ_API_KEY")
except Exception:
    api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    st.error(
        "GROQ_API_KEY موجود نہیں۔ "
        "براہ کرم Streamlit Cloud → Manage app → Settings → Secrets میں API key شامل کریں۔"
    )
    st.stop()

try:
    client = Groq(api_key=api_key)
except Exception:
    st.error("Groq API connection initialize نہیں ہو سکا۔ اپنی API configuration چیک کریں۔")
    st.stop()

# ==========================================
# 4. BRAND HEADER
# ==========================================

st.markdown("""
<div class="brand-hero">

    <div class="brand-title">
        وسیلہ آن لائن سٹور
    </div>

    <div class="brand-slogan">
        وسیلہ ۔۔۔۔۔ ہر گھر کا سہارا
    </div>

    <div class="brand-contact">
        ☎ 03105613157
    </div>

</div>
""", unsafe_allow_html=True)

# ==========================================
# 5. INTRODUCTION
# ==========================================

st.markdown("""
<div class="intro-panel">

    <h2>خوش آمدید! اپنی پسندیدہ مصنوعات تلاش کریں</h2>

    <p>
    روزمرہ استعمال کی مصنوعات کے بارے میں معلومات حاصل کریں،
    مختلف مصنوعات کا موازنہ کریں اور بہتر خریداری کا فیصلہ کریں۔
    اپنا سوال لکھیں اور وسیلہ AI سے رہنمائی حاصل کریں۔
    </p>

</div>
""", unsafe_allow_html=True)

# ==========================================
# 6. FEATURE CARDS
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🔍</div>
        <div class="feature-title">مصنوعات کی تلاش</div>
        <div class="feature-description">
        مطلوبہ چیز کے بارے میں معلومات
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">⚖️</div>
        <div class="feature-title">مصنوعات کا موازنہ</div>
        <div class="feature-description">
        خصوصیات اور فرق جانیں
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">💡</div>
        <div class="feature-title">بہتر انتخاب</div>
        <div class="feature-description">
        خریداری میں مفید رہنمائی
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div style="
    direction:rtl;
    text-align:center;
    color:#47705a;
    font-family:'Noto Nastaliq Urdu',serif;
    font-size:14px;
    padding:10px;
">
مثالیں: چاول، واشنگ پاؤڈر، کوکنگ آئل، صابن، آٹا
</div>
""", unsafe_allow_html=True)

# ==========================================
# 7. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="
        direction:rtl;
        text-align:center;
        padding:15px 5px;
    ">
        <div style="font-size:35px;">🛍️</div>
        <div style="
            font-family:'Noto Nastaliq Urdu',serif;
            font-size:23px;
            font-weight:700;
            color:#ffe1a0;
        ">
            وسیلہ آن لائن سٹور
        </div>
        <div style="
            font-family:'Noto Nastaliq Urdu',serif;
            color:white;
            font-size:15px;
        ">
            ہر گھر کا سہارا
        </div>
        <div style="color:#ffe1a0;font-weight:700;margin-top:10px;">
            03105613157
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    language = st.selectbox(
        "جواب کی زبان منتخب کریں / Response Language",
        options=[
            "Urdu Script (اردو)",
            "Roman Urdu",
            "English"
        ],
        index=0
    )

    if st.button("🗑️ چیٹ صاف کریں / Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption(
        "وسیلہ AI آپ کے سوالات کے جوابات اور مصنوعات کے بارے میں عمومی رہنمائی فراہم کرتا ہے۔"
    )

# ==========================================
# 8. LANGUAGE CONFIGURATION
# ==========================================

if language == "Urdu Script (اردو)":

    system_prompt = """
You are Waseela AI, the helpful AI assistant of Waseela Online Store.

Always respond in clear, natural Urdu using Urdu script.

Your purpose is to help customers understand products, compare options,
learn about everyday items and make informed purchasing decisions.

Be polite, professional, informative and easy to understand.

Never invent product prices, specifications, ingredients, certifications,
manufacturer claims or availability.

If you do not have verified product information, clearly say so.

For health, safety or technical questions, provide general educational
information and recommend checking official manufacturer instructions
or consulting a qualified professional when appropriate.

Use clear Urdu headings and bullet points when useful.
"""

    input_placeholder = "چاول، واشنگ پاؤڈر یا کوئی بھی سوال یہاں لکھیں..."

    welcome_text = """
السلام علیکم! 🌿

**وسیلہ آن لائن سٹور** میں خوش آمدید!

میں وسیلہ AI ہوں۔ آپ مجھ سے مصنوعات، روزمرہ استعمال کی اشیاء،
ان کی خصوصیات، موازنہ اور عمومی معلومات کے بارے میں سوال کر سکتے ہیں۔

مثال کے طور پر:
- چاول کی اقسام میں کیا فرق ہے؟
- واشنگ پاؤڈر کا انتخاب کیسے کریں؟
- کوکنگ آئل کے بارے میں معلومات دیں۔

بتائیے، میں آپ کی کیا مدد کر سکتا ہوں؟
"""

    thinking_text = "وسیلہ AI آپ کے سوال کا جواب تیار کر رہا ہے..."

elif language == "Roman Urdu":

    system_prompt = """
You are Waseela AI, the helpful AI assistant of Waseela Online Store.

Always respond in natural, polite Roman Urdu.

Help customers understand products, compare options and make informed
purchasing decisions.

Never invent product prices, specifications, ingredients, certifications
or availability. Clearly disclose when verified information is unavailable.

Give clear, practical and informative answers.
"""

    input_placeholder = "Chawal, washing powder ya koi bhi sawal likhein..."

    welcome_text = """
Assalam-o-Alaikum! 🌿

Waseela Online Store mein khush aamdeed!

Main Waseela AI hoon. Aap mujh se products, unki khasusiyat,
comparison aur rozmarra istemal ki cheezon ke bare mein sawal kar sakte hain.

Batayein, main aap ki kya madad kar sakta hoon?
"""

    thinking_text = "Waseela AI soch raha hai..."

else:

    system_prompt = """
You are Waseela AI, the helpful AI assistant of Waseela Online Store.

Help customers understand everyday products, compare alternatives,
learn about product characteristics and make informed purchasing decisions.

Be professional, clear, friendly and informative.

Never invent product prices, specifications, ingredients, certifications,
manufacturer claims or availability.

If verified information is unavailable, say so clearly.

For health, safety or technical questions, provide general educational
information and recommend official manufacturer instructions or qualified
professional advice when appropriate.
"""

    input_placeholder = "Ask about rice, washing powder, cooking oil or anything else..."

    welcome_text = """
Hello! 🌿

Welcome to Waseela Online Store!

I am Waseela AI. You can ask me about products, everyday household items,
their features, comparisons and general information.

How can I help you today?
"""

    thinking_text = "Waseela AI is preparing your answer..."

# ==========================================
# 9. CHAT HISTORY
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": welcome_text}
    ]

if "lang" not in st.session_state:
    st.session_state.lang = language

if st.session_state.lang != language:
    st.session_state.messages = [
        {"role": "assistant", "content": welcome_text}
    ]
    st.session_state.lang = language

# ==========================================
# 10. CHAT DISPLAY
# ==========================================

st.markdown("""
<div style="
    text-align:center;
    color:#14583c;
    font-size:22px;
    font-weight:800;
    padding:12px 0;
">
    💬 وسیلہ AI سے بات کریں
</div>
""", unsafe_allow_html=True)

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        if language == "Urdu Script (اردو)":
            st.markdown(
                f'<div class="urdu-text">{msg["content"]}</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(msg["content"])

# ==========================================
# 11. CHAT INPUT AND GROQ RESPONSE
# ==========================================

user_prompt = st.chat_input(input_placeholder)

if user_prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    api_messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    for message in st.session_state.messages:
        api_messages.append({
            "role": message["role"],
            "content": message["content"]
        })

    try:

        with st.chat_message("assistant"):

            with st.spinner(thinking_text):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=api_messages,
                    temperature=0.3,
                    max_tokens=1500
                )

                reply = response.choices[0].message.content

                if not reply:
                    reply = "معذرت، جواب تیار نہیں ہو سکا۔ دوبارہ کوشش کریں۔"

            if language == "Urdu Script (اردو)":
                st.markdown(
                    f'<div class="urdu-text">{reply}</div>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(reply)

        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

    except Exception as e:

        st.error(
            "معذرت! اس وقت AI سروس سے رابطہ نہیں ہو سکا۔ "
            "براہ کرم کچھ دیر بعد دوبارہ کوشش کریں۔"
        )

        st.caption(f"Technical details: {type(e).__name__}: {str(e)}")

        # Remove failed user message from saved conversation
        if (
            st.session_state.messages
            and st.session_state.messages[-1]["role"] == "user"
        ):
            st.session_state.messages.pop()

# ==========================================
# 12. BRAND FOOTER
# ==========================================

st.markdown("""
<div class="brand-footer">

    <strong>وسیلہ آن لائن سٹور</strong><br>

    وسیلہ ۔۔۔۔۔ ہر گھر کا سہارا<br>

    رابطہ: 03105613157<br>

    <span style="font-family:Inter,sans-serif;font-size:11px;">
        Powered by Waseela AI
    </span>

</div>
""", unsafe_allow_html=True)
