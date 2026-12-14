import re
import streamlit as st
from datetime import datetime

st.set_page_config(page_title="EmoCare AI", page_icon="💜", layout="centered")

# EmoCare AI is an educational prototype. It does not diagnose or provide therapy.
EMOTION_KEYWORDS = {
    "Sadness": ["sad", "down", "lonely", "empty", "cry", "unhappy", "hopeless", "upset", "disappointed"],
    "Stress": ["stress", "stressed", "pressure", "overwhelmed", "exam", "deadline", "too much", "tired"],
    "Frustration": ["frustrated", "annoyed", "irritated", "angry", "mad", "fed up"],
    "Anxiety-like language": ["anxious", "anxiety", "nervous", "worried", "scared", "panic", "afraid"],
    "Happiness": ["happy", "great", "excited", "joy", "good", "wonderful", "proud", "grateful"],
}

RESPONSES = {
    "Sadness": "That sounds difficult, and it makes sense that you would want someone to listen. Would it help to tell me what has been weighing on you? You could also consider talking with someone you trust.",
    "Stress": "It sounds like a lot is happening at once. You do not have to solve everything in one moment. If it feels manageable, choose one small next step and take a short pause.",
    "Frustration": "That situation sounds frustrating. It may help to pause for a moment, then separate what you can control from what you cannot. What part is bothering you most?",
    "Anxiety-like language": "It sounds like you may be feeling worried or on edge. Try noticing five things around you and taking a few comfortable, unforced breaths. Is there someone supportive you could talk to?",
    "Happiness": "That is lovely to hear! What do you think contributed to this positive moment? Taking a moment to recognise it can help you remember what matters to you.",
    "Neutral": "Thank you for sharing that with me. I am here to help you think it through. Can you tell me a little more about what happened?"
}

def detect_emotion(message: str):
    """Simple keyword-based text-tone estimate; not a clinical emotion assessment."""
    text = message.lower()
    scores = {}
    for emotion, words in EMOTION_KEYWORDS.items():
        scores[emotion] = sum(1 for word in words if re.search(r"\b" + re.escape(word) + r"\b", text))
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return "Neutral", scores
    return best, scores

def safety_flag(message: str):
    """Conservative phrase check to encourage immediate human support when needed."""
    text = message.lower()
    urgent_phrases = [
        "i might hurt myself", "i want to hurt myself", "i may hurt myself",
        "i am in danger", "someone is hurting me", "i don't feel safe",
        "i do not feel safe", "i might hurt someone"
    ]
    return any(phrase in text for phrase in urgent_phrases)

def make_reply(message: str):
    if safety_flag(message):
        return (
            "I’m really glad you told me. This chatbot cannot provide emergency help. "
            "Please tell a trusted adult or another person near you right now and ask them to stay with you. "
            "If anyone is in immediate danger, contact your local emergency service now. "
            "You deserve support from a real person."
        ), "Safety support"
    emotion, _ = detect_emotion(message)
    return RESPONSES[emotion], emotion

if "messages" not in st.session_state:
    st.session_state.messages = []
if "moods" not in st.session_state:
    st.session_state.moods = []

st.title("💜 EmoCare AI")
st.caption("An educational emotional-wellness chatbot prototype")
st.info("EmoCare AI estimates the tone of text using simple keywords. It is not a therapist, diagnostic tool, or emergency service. Avoid entering names or private personal information.")

with st.sidebar:
    st.header("About this project")
    st.write("A free, local-first demonstration of text-based emotion recognition and empathetic response design.")
    st.subheader("Mood check-in")
    mood = st.selectbox("How are you feeling right now?", ["Choose one", "Happy", "Calm", "Stressed", "Sad", "Frustrated", "Worried", "Not sure"])
    if st.button("Save mood check-in"):
        if mood != "Choose one":
            st.session_state.moods.append({"mood": mood, "time": datetime.now().strftime("%H:%M")})
            st.success("Mood added for this session.")
        else:
            st.warning("Please choose a mood first.")
    if st.session_state.moods:
        st.write("**This session's check-ins**")
        for item in st.session_state.moods[-5:]:
            st.write(f"• {item['time']} — {item['mood']}")
    st.divider()
    if st.button("Clear conversation and mood data"):
        st.session_state.messages = []
        st.session_state.moods = []
        st.rerun()

st.subheader("Chat")
for item in st.session_state.messages:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])
        if item.get("emotion"):
            st.caption(f"Detected text tone: {item['emotion']}")

prompt = st.chat_input("Write what is on your mind…")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    reply, emotion = make_reply(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply, "emotion": emotion})
    st.rerun()

st.divider()
st.caption("Privacy note: this prototype does not connect to an external AI API or intentionally save chat messages to a database. Session data is held in the running app session and is cleared when you clear it or the session ends.")
st.caption("For ongoing or serious concerns, speak with a trusted adult or qualified professional. If there is immediate danger, contact local emergency services.")
