# AI Engineering Journey

I'm a software developer learning AI engineering by building. Each task adds one new skill, ending in a full project.

## Progress

| # | Task | What it covers | Status |
|---|---|---|---|
| 1 | Chat log analyzer | Python basics, JSON, dataclasses | Done |
| 2 | First LLM API call | API keys, messages, tokens, cost | Done |
| 3 | Terminal chatbot with memory | Chat history, streaming, error handling | Next |
| 4 | Messy text to clean JSON | Prompting, structured output | |
| 5 | Search by meaning | Embeddings, vector search | |
| 6 | Ask questions about documents | RAG: chunking, retrieval | |
| 7 | Test the RAG bot | Evals | |
| 8 | Assistant that uses tools | Tool calling, agents | |
| 9 | Put it online | FastAPI, Docker, deployment | |
| 10 | Main project | Everything together | |

## Task 1: Chat log analyzer

Reads a chat log from `chat_logs.json` and:

- skips empty messages
- counts tokens per role
- searches messages by keyword, ignoring case
- saves a summary to `summary.json`

Run it (needs Python 3.9 or newer, no packages to install):

```bash
python .\Task1_chat_log_analyzer\task1.py
```

Example `summary.json`:

```json
{
    "total_message_count": 5,
    "total_tokens": 29,
    "token_distribution": {
        "user": 9,
        "assistant": 17,
        "system": 3
    }
}
```

## Task 2: Ask an LLM

A terminal app that sends your questions to Gemini, which answers as Arthur Morgan from RDR2. It:

- shows the tokens used and the cost of every answer
- saves each question and answer to `call_logs.json`
- keeps running if an API call fails
- supports `clear` to empty the log and `quit` to exit

It has no memory yet, so every question is a fresh start. That comes in Task 3.

Install the packages:

```bash
pip install google-genai python-dotenv
```

Get a free API key from [Google AI Studio](https://aistudio.google.com/api-keys) and put it in a file called `.env` in the main folder:

```
API_KEY=your-key-here
```

Run it:

```bash
python .\Task2_ask_an_llm\task2.py
```