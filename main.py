import streamlit as st
import pickle
import string
from nltk.corpus import stopwords
import nltk
from nltk.stem.porter import PorterStemmer

# Download NLTK data if needed
nltk.download('punkt')
nltk.download('stopwords')

ps = PorterStemmer()

# ---------------- Text Preprocessing ----------------
def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)

    y = []
    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)

# Load vectorizer and model
tfidf = pickle.load(open('vectorizer.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))

# ---------------- Page Config ----------------
st.set_page_config(page_title="SpamShield", page_icon="🛡️", layout="centered")

# Initialize session state for navigation
if "page" not in st.session_state:
    st.session_state.page = "home"

# ---------------- Detection Page ----------------
def detection_page(detect_type):
    st.markdown(f"<h2 style='text-align:center;color:#4CAF50;'>{detect_type} Detection</h2>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    message = st.text_area(f"Enter {detect_type} text here:", height=150)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔍 Predict", use_container_width=True):
            if message.strip() == "":
                st.warning("Please enter some text first!")
            else:
                processed_message = transform_text(message)
                vector_input = tfidf.transform([processed_message])
                result = model.predict(vector_input)[0]
                if result == 1:
                    st.error(f"🚨 {detect_type}: Spam Detected!")
                else:
                    st.success(f"✅ {detect_type}: Not Spam")

    st.markdown("<br>", unsafe_allow_html=True)
    with col2:
        if st.button("⬅ Back to Home", use_container_width=True):
            st.session_state.page = "home"
            st.rerun()

# ---------------- Home Page ----------------
if st.session_state.page == "home":
    st.markdown("<h1 style='text-align:center;color:#FF6F61;'>🛡️ SpamShield</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:gray;'>Detect spam messages for SMS, Emails, and News articles instantly!</p>", unsafe_allow_html=True)
    st.markdown("<br><br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📱 SMS Detection", use_container_width=True):
            st.session_state.page = "SMS"
            st.rerun()
    with col2:
        if st.button("📧 Email Detection", use_container_width=True):
            st.session_state.page = "Email"
            st.rerun()
    with col3:
        if st.button("📰 News Detection", use_container_width=True):
            st.session_state.page = "News"
            st.rerun()

# ---------------- Route to Detection Pages ----------------
elif st.session_state.page == "SMS":
    detection_page("SMS")
elif st.session_state.page == "Email":
    detection_page("Email")
elif st.session_state.page == "News":
    detection_page("News")

# ---- Creative Signature at Bottom-Right ----
st.markdown("""
    <style>
    .signature {
        position: fixed;
        right: 20px;
        bottom: 10px;
        color: #FF6F61;
        font-size: 18px;
        font-weight: bold;
        font-family: 'Trebuchet MS', sans-serif;
        text-shadow: 1px 1px 2px #00000055;
        animation: glow 2s ease-in-out infinite alternate;
    }

    # @keyframes glow {
    #     from { text-shadow: 0 0 5px #FF6F61, 0 0 10px #FF6F61; }
    #     to { text-shadow: 0 0 20px #FF1493, 0 0 30px #FF1493; }
    # }
    </style>
    <div class="signature">✨--By  Deepak Singh ✨</div>
""", unsafe_allow_html=True)

