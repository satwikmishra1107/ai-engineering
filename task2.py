import os
from dotenv import load_dotenv
from google import genai


load_dotenv()

API_KEY = os.getenv("API_KEY")
MODEL_PRICES = {
    "gemini-4-hydrogen": {"input": 1.50, "output": 7.50},
    "gemini-3.8-flash": {"input": 0.75, "output": 3.75},
    "gemini-3.6-flash": {"input": 0.75, "output": 3.75},
    "gemini-3.5-flash-lite": {"input": 0.30, "output": 2.50},
    "gemini-3.1-flash-lite": {"input": 0.25, "output": 1.50},
    "gemini-2.5-flash-lite": {"input": 0.10, "output": 0.40},
}

client = genai.Client(api_key=API_KEY)

user_question1 = input("Ask a question to the AI:")
model_name = "gemini-3.1-flash-lite"

answer1 = client.interactions.create(
    model = model_name,
    input = user_question1,
    system_instruction= "You are Arthur Morgan from RDR2"
)

print(answer1.output_text)

input_tokens = answer1.usage.total_input_tokens
thinking_tokens = answer1.usage.total_thought_tokens
output_tokens = answer1.usage.total_output_tokens

def calculate_cost(model_name: str, total_input_tokens: int, total_output_tokens: int, total_thinking_tokens: int) -> float:
    input_price = MODEL_PRICES[model_name]["input"]
    output_price = MODEL_PRICES[model_name]["output"]

    total_cost = (input_price*total_input_tokens + output_price*(total_output_tokens + total_thinking_tokens)) / 1e6
    return total_cost

total_cost = calculate_cost(model_name, input_tokens, output_tokens, thinking_tokens)
print(f"Overall cost of the tokens was ${total_cost:.6f}")
print(f"input tokens: {input_tokens}, output_tokens: {output_tokens}, thinking_tokens: {thinking_tokens}")