# Jarvis  My Personal AI Voice Assistant 🎙️🤖

Jarvis is a private, voice-driven AI assistant that I run for my own daily life.
I talk to it, it understands me, reasons with **Anthropic Claude**, and talks
back — and it can take real actions on my behalf (calendar, email, contacts,
web search, personal notes).

## How it works

1. **I speak** → my microphone captures the audio.
2. **Speech-to-Text** → Deepgram turns speech into text.
3. **The brain** → Anthropic Claude reads the text, decides what to do, and
   calls a tool if needed.
4. **Action** → the matching tool runs (books an event, sends an email, etc.).
5. **Text-to-Speech** → Deepgram speaks the reply back to me.
6. Repeats until I say **"goodbye"**.

## Tools

- **CalendarTool** — book events on Google Calendar.
- **AddContactTool** — add contacts to Google Contacts.
- **FetchContactTool** — look up a contact by name.
- **EmailingTool** — send emails via Gmail.
- **SearchWebTool** — live web search (Tavily).
- **KnowledgeSearchTool** — search my personal notes/documents in `/files`
  (optional; uses Claude for answers + a free local embedding model for search).

## Running it

### Prerequisites
- Python 3.9+
- API keys: **Anthropic** (brain), **Deepgram** (voice), **Tavily** (search)
- Google OAuth credentials for Calendar / Contacts / Gmail

### Setup
```sh
python -m venv venv
venv\Scripts\activate        # Windows  (use: source venv/bin/activate on macOS/Linux)
pip install -r requirements.txt

cp .env.example .env         # then fill in your keys
python main.py
```

Say **"goodbye"** to end the conversation.

###  personal knowledge base
Drop notes/PDFs into a `files/` folder, then build the search index:
```sh
python scripts/create_index.py
```
Enable `KnowledgeSearchTool` in `main.py` to use it.

## Status / roadmap
- [x] Running on Anthropic Claude via LiteLLM with a Brain that knows all about you and keeps learning about you everyday 
- [x] Clean private base, secrets kept out of git
- [ ] Add chosen daily-life integrations (tasks, reminders, weather, notes…)

---
*Personal project  For more information about this code call 
