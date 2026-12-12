# AI Engineering Mentor (Live Chatbot)

**[Try the live app](https://veera-ai-mentor.streamlit.app/)**

A chatbot that explains AI engineering topics in simple words, built with a free LLM API (Groq) and Streamlit.

## How it works
- The model has no memory, so the app stores the conversation in `st.session_state` and sends the recent messages with every request
- A system prompt sets the mentor persona and tells it to say "I'm not sure" instead of guessing
- Safety limits: 500 characters per message, 10 messages per session, only the last 10 messages sent to the model
- Errors (bad key, rate limit) show clear messages instead of crashing
- The API key is stored in Streamlit secrets, never in the code

## What I learned
- The same question gets very different answers with different system prompts
- The model forgets everything between calls unless you resend the history
- LLMs hallucinate: when I asked for a quiz on "my Days 1 to 6", it invented a PyTorch course because it had no way of knowing what I had actually built. The fix is to put the real facts in the prompt, which leads to RAG.

## Limitations
- Uses a free tier with rate limits, so it may sometimes say it is busy
- Small model: it can make mistakes, so double-check important facts
- The session limit resets when the page is refreshed

## Run locally
1. pip install -r requirements.txt
2. Create .streamlit/secrets.toml containing: GROQ_API_KEY = "your_key"
3. streamlit run app.py

## Tools
Python, Groq API (OpenAI-compatible), OpenAI Python SDK, Streamlit, Streamlit Community Cloud
