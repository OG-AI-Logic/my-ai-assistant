# My AI Assistant

One app that grows over six episodes of **Build Your Own AI Assistant** on YouTube: youtube.com/@OG_AI_Logic

| Episode | What we add | Code |
|---|---|---|
| 1 | A chat that remembers | tag `ep1` |
| 2 | House rules + turn messages into a plan | tag `ep2` |
| 3 | It reads my notes | tag `ep3` |
| 4 | Tools: reminders and notes | tag `ep4` |
| 5 | Tests ("Run checks") | tag `ep5` |
| 6 | Password, daily limit, approve first, guard | tag `ep6` |

## Run it
1. Install Python from python.org.
2. In this folder: `pip install -r requirements.txt`
3. Get a free key at https://aistudio.google.com/apikey, rename `.env.example` to `.env`, paste the key.
4. `streamlit run assistant.py`

To get the code for one episode, pick its tag in the branch menu on GitHub (for example `ep1`), then Code → Download ZIP.

Free tier note: Gemini's free tier allows about 15 requests a minute.
