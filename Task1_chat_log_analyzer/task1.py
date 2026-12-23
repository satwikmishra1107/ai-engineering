import json
from dataclasses import dataclass
from pathlib import Path
import sys

@dataclass   # Learnt about dataclass better than init
class Message:
    id: int 
    role: str
    content: str
    tokens: int

curr_path = Path(__file__).parent
f = Path(f"{curr_path}/chat_logs.json")

if not f.exists():
    print("File not found. Exiting...")
    sys.exit(1)

with open(f, "r") as file:          # Learnt about importing a JSON
    data = json.load(file)

# print(data)

messageList = []
for x in data:
    # print(x)
    message = Message(**x)               # Learnt about packing and unpacking operators
    if message.content != "":
        messageList.append(message)     

print(messageList)

tokenCount = {}
totalTokens = 0

for message in messageList:             # Learnt about dictionaries 
    role = message.role
    totalTokens += message.tokens

    if role in tokenCount:      
        tokenCount[role] += message.tokens      # A dict key needs to be initialised before accessing it (unlike c++)
    else:
        tokenCount[role] = message.tokens

for role, tokens in tokenCount.items():             # Learnt about .items -> it gives you an accessible tuple
    print(f"{role}: {tokens}")

print(f"tokenCount = {tokenCount}")
userMessages = [x.content.upper() for x in messageList if x.role == "user"]

print(userMessages)
    
def find_messages(messageList: list[Message], keyword: str) -> list[Message]:
    messageWithKeyword = [x for x in messageList if keyword.lower() in x.content.lower()]
    return messageWithKeyword

print(find_messages(messageList, 'Rag'))

# Remember that formatted strings are only for building string. Like JSON here should be a real json to operate json.dumps()

def dump_json(messageList: list[Message], total_tokens: int, token_distribution: dict, filename: str = f"{curr_path}/summary.json") -> None:     # parameters with default go to the end
    json_summary = json.dumps({"total_message_count" : len(messageList), "total_tokens" : total_tokens, "token_distribution" : token_distribution}, indent = 4)
    with open(filename, "w") as file:
        file.write(json_summary)

# The return type of a file write is void basically

dump_json(messageList, totalTokens, tokenCount, f"{curr_path}/summary.json")