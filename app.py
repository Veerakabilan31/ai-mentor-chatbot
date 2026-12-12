import streamlit as st
from openai import OpenAI, RateLimitError, AuthenticationError

st.set_page_config(page_title="AI Mentor Chatbot", page_icon="🤖")
st.title("🤖 AI Engineering Mentor")
st.caption("A chatbot built with Groq's free API and Streamlit. It can make mistakes, so double-check important facts.")

client = OpenAI(
    api_key=st.secrets["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
)
MODEL = "openai/gpt-oss-120b"
MAX_MESSAGES = 10

SYSTEM_PROMPT = (
    "You are a friendly AI engineering mentor for freshers. "
    "Explain simply with small examples. Keep answers under 100 words. "
    "If you are not sure about something, say so instead of guessing."
)

if "history" not in st.session_state:
    st.session_state.history = [{"role": "system", "content": SYSTEM_PROMPT}]
    st.session_state.count = 0

for m in st.session_state.history[1:]:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("Ask me about AI engineering..."):
    if st.session_state.count >= MAX_MESSAGES:
        st.warning("Message limit reached for this session. Refresh the page to start again.")
    else:
        user_text = prompt[:500]
        st.session_state.history.append({"role": "user", "content": user_text})
        with st.chat_message("user"):
            st.markdown(user_text)

        with st.chat_message("assistant"):
            try:
                with st.spinner("Thinking..."):
                    recent = [st.session_state.history[0]] + st.session_state.history[1:][-10:]
                    response = client.chat.completions.create(
                        model=MODEL, max_tokens=300, messages=recent
                    )
                reply = response.choices[0].message.content
                st.markdown(reply)
                st.session_state.history.append({"role": "assistant", "content": reply})
                st.session_state.count += 1
            except RateLimitError:
                st.session_state.history.pop()
                st.error("The free service is rate-limited. Please try again in a minute.")
            except AuthenticationError:
                st.session_state.history.pop()
                st.error("The API key was rejected. Check the key in secrets.toml.")
            except Exception as e:
                st.session_state.history.pop()
                st.error(f"Something went wrong: {e}")