import os
from dotenv import load_dotenv
from google import genai
import json
from pathlib import Path
import sys
from dataclasses import dataclass, asdict

@dataclass
class Logs:
   question: str
   answer: str
   tokens: int
   cost: float

load_dotenv()

API_KEY = os.getenv("API_KEY")
client = genai.Client(api_key=API_KEY)

curr_path = Path(__file__).parent
f = Path(f"{curr_path}/call_logs.json")

current_logs = []

if f.exists():
  with open (f, "r") as file:
    current_logs = json.load(file) 

MODEL_PRICES = {
    "gemini-4-hydrogen": {"input": 1.50, "output": 7.50},
    "gemini-3.8-flash": {"input": 0.75, "output": 3.75},
    "gemini-3.6-flash": {"input": 0.75, "output": 3.75},
    "gemini-3.5-flash-lite": {"input": 0.30, "output": 2.50},
    "gemini-3.1-flash-lite": {"input": 0.25, "output": 1.50},
    "gemini-2.5-flash-lite": {"input": 0.10, "output": 0.40},
}
model_name = "gemini-3.1-flash-lite"

while(True):
    user_question = input("Ask a question to the AI (no memory): (Type quit if you wanna exit or clear if you want to clear the logs)")

    if("quit".lower() == user_question.lower()):
       break
    
    if("clear".lower() == user_question.lower()):
        current_logs = []
        if f.exists():
            with open (f, "w") as file:
                file.write("[]")
        continue    
        
    try:
        answer = client.interactions.create(
            model = model_name,
            input = user_question,
            system_instruction= "You are Arthur Morgan from RDR2"
        )
    except Exception as e:
       print(f"Something went wrong: {e}")
       continue

    print(answer.output_text)

    input_tokens = answer.usage.total_input_tokens
    thinking_tokens = answer.usage.total_thought_tokens
    output_tokens = answer.usage.total_output_tokens

    total_tokens = input_tokens + output_tokens + thinking_tokens

    def calculate_cost(model_name: str, total_input_tokens: int, total_output_tokens: int, total_thinking_tokens: int) -> float:
        input_price = MODEL_PRICES[model_name]["input"]
        output_price = MODEL_PRICES[model_name]["output"]

        total_cost = (input_price*total_input_tokens + output_price*(total_output_tokens + total_thinking_tokens)) / 1e6
        return total_cost

    total_cost = calculate_cost(model_name, input_tokens, output_tokens, thinking_tokens)
    print(f"Overall cost of the tokens was ${total_cost:.6f}")
    print(f"input tokens: {input_tokens}, output_tokens: {output_tokens}, thinking_tokens: {thinking_tokens}")

    # new_logs = {"question": user_question, "answer": answer.output_text, "tokens": total_tokens, "cost": total_cost}

    new_logs = Logs(user_question, answer.output_text, total_tokens, total_cost)

    # print(new_logs)
    current_logs.append(asdict(new_logs))
    logs = json.dumps(current_logs, indent=4)

    # Here current_logs is a list that contains a dictionary inside it.

    with open(f, "w") as file:
       file.write(logs)
