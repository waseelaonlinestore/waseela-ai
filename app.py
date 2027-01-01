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
        direction: ltr;
        unicode-bidi: isolate;
        display: inline-block;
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
        "1. تعارف اور کہاں کہاں پائی جاتی ہے: یہ چیز کیا ہے اور دنیا میں کہاں کہاں پائی جاتی ہے، اگائی یا استعمال ہوتی ہے۔\n"
        "2. مختلف کلچرز کے حساب سے پکانے یا استعمال کے طریقے: اگر خوراک یا جڑی بوٹی وغیرہ ہے تو پاکستانی، بھارتی، عربی، ترکی، چینی، یورپی وغیرہ مختلف کلچرز کے مطابق پکانے کے طریقے اور مشہور کھانے۔ اگر غیر خوراکی چیز ہے تو اس کے استعمال کے مختلف طریقے۔\n"
        "3. طبی فوائد: اس کے صحت کے لیے فوائد اور غذائی خصوصیات۔\n"
        "4. مضرات اور احتیاط: ممکنہ نقصانات، زیادہ استعمال کے مضر اثرات، الرجی اور کس کو احتیاط کرنی چاہیے۔\n"
        "5. سیفٹی اور بہتر انتخاب: اسے محفوظ طریقے سے استعمال کرنے کے اصول، معیار کی پہچان، موازنہ اور بہترین انتخاب کے مشورے۔\n\n"
        "اہم ہدایت: جواب کے درمیان میں اسٹور یا ویب سائٹ کی تشہیر یا آرڈرنگ کا اصرار ہرگز نہ کریں۔ "
        "ویب سائٹ اور فون نمبر خود سے بار بار نہ لکھیں کیونکہ وہ ہر جواب کے آخر میں حوالہ کے طور پر الگ سے دکھائے جاتے ہیں۔ "
        "جواب خالص، آسان اور فصیح اردو رسم الخط (نستعلیق) میں دیں اور غیر ضروری انگریزی الفاظ سے گریز کریں تاکہ تحریر کی ترتیب درست رہے۔"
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
        "1. Introduction & Where it is found: What it is and where in the world it is found, grown, or used.\n"
        "2. Cooking/Preparation methods across cultures: For foods/herbs, explain how different cultures (Pakistani, Indian, Arabic, Turkish, Chinese, European, etc.) cook or prepare it. For non-food items, explain different usage methods.\n"
        "3. Health/Medical benefits.\n"
        "4. Disadvantages/Harms & Precautions: Possible side effects, overuse risks, and safety warnings.\n"
        "5. Safety tips, quality checks, comparison, and better choice.\n\n"
        "IMPORTANT: Do not turn the main answer into a store advertisement. Do NOT repeatedly write website or phone numbers in the middle of the answer—they are already displayed at the end as a reference footer. "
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
        "2. Cooking/Preparation methods across different cultures (or usage methods for non-food items).\n"
        "3. Health/Medical benefits.\n"
        "4. Disadvantages/Harms & Safety precautions.\n"
        "5. Safety tips, quality checks, comparison, and better choice.\n\n"
        "IMPORTANT: Do not restrict answers to store promotions. Do NOT put website or phone numbers in the middle of the answer—they are shown at the end as a reference footer. "
        "Respond in clear, polite, and helpful English."
    )
    input_placeholder = "Ask Waseela Assistant about anything..."
    welcome_text = (
        "Hello! I am your Waseela Assistant. "
        "You can ask me about any item or topic—where it is found, cooking methods across different cultures, health benefits, disadvantages, and safety tips. "
        "What would you like to learn about today?"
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
        if msg["role"] == "assistant":
            content_to_show = fix_bidi(msg["content"])
            st.markdown(content_to_show, unsafe_allow_html=True)
            # Show website and phone number ONLY at the end as reference
            st.markdown(REFERENCE_FOOTER_HTML, unsafe_allow_html=True)
        else:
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

if urdu_mode:
    st.markdown('</div>', unsafe_allow_html=True)
