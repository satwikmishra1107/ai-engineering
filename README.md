# AI Engineering Journey

I'm a software developer learning AI engineering by building. Each task adds one new skill, ending in a full project.

## Progress

| # | Task | What it covers | Status |
|---|---|---|---|
| 1 | Chat log analyzer | Python basics, JSON, dataclasses | Done |
| 2 | First LLM API call | API keys, messages, tokens, cost | Next |
| 3 | Terminal chatbot with memory | Chat history, streaming, error handling | |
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