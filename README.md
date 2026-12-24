# AI Research Agent
Single-agent research app: CrewAI + Groq (openai/gpt-oss-120b) + DuckDuckGo + Streamlit.

## Deploy on Streamlit Community Cloud
1. Get a free key at https://console.groq.com/keys
2. Upload these files to a GitHub repository.
3. At https://share.streamlit.io create an app from the repository, main file `app.py`.
4. In Advanced settings choose Python 3.12 and add the secret:
   `GROQ_API_KEY = "your_key_here"`

Never put your real key in GitHub.
