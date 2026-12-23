# Task 2: Ask an LLM
 
A script that asks you for a question, sends it to Gemini, prints the answer, and tells you what it cost.
 
## Steps
 
- [x] 1. Load your API key from a `.env` file
- [x] 2. Ask the user for a question in the terminal
- [x] 3. Send it to the model and print the answer
- [x] 4. Print the input tokens and output tokens
- [x] 5. Write `calculate_cost(...)` that returns the cost in USD at the paid price
- [ ] 6. Give the model a system instruction, so it answers in a style you choose
- [ ] 7. Add each call to `call_log.json`: question, answer, tokens, cost. Old entries must stay.
 
## Rules
 
- [ ] The API key never appears in your code, and `.env` never shows up in `git status`
- [ ] Use a dataclass for one log entry
- [ ] Type hints on every function
- [ ] Use `snake_case` names
- [ ] No crash if the API call fails. Print a clear error instead. Use `try` / `except` this time.
- [ ] No crash if `call_log.json` doesn't exist yet
 
## Done when
 
You run it twice with different questions, both answers print, and `call_log.json` has 2 entries.
 
## Think about it
 
Ask the exact same question twice. Is the answer the same? Why or why not?
 