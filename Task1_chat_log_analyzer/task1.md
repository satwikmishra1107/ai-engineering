# Task 1: Chat Log Analyzer

## Steps

- [x] 1. Load the JSON file
- [x] 2. Turn each entry into a `Message` object using a dataclass
- [x] 3. Skip messages with empty content
- [x] 4. Print the total tokens per role, e.g. `user: 9`
- [x] 5. Print all user messages in uppercase, using a list comprehension
- [x] 6. Write `find_messages(messages, keyword)` that returns the messages containing that word, ignoring case
- [ ] 7. Save a summary to `summary.json` with the total message count, total tokens, and tokens per role

## Rules

- [x] Run it inside a virtual env (venv)
- [ ] Use type hints on your functions
- [ ] Write at least one function with a default argument
- [x] Don't crash if `chat_logs.json` is missing. Print a clear error instead.

## Done when

Running `python task1.py` prints the results and creates `summary.json`.