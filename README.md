# Study Bot (Gemini)

A terminal chatbot that answers one study question at a time using the Google Gemini API.

## Get a free API key
1. Go to https://aistudio.google.com/apikey
2. Create an API key and copy it.

## Setup
```
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and paste your key:
```
GEMINI_API_KEY=your_real_key
```
Never commit `.env`.

## Run
```
python chatbot.py
```
Type a question and press Enter. Type `quit` to exit.

## Notes
- Free tier is rate-limited; the app waits 1 second between questions.
- If you get a "model not found" error, run `python list_models.py` and set `MODEL` in `chatbot.py` to a current name (drop the `models/` prefix).
- Change `SYSTEM_PROMPT` in `chatbot.py` to change the bot's tone.
