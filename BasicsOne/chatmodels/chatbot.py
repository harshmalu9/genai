from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage


model = init_chat_model("mistral-small-2603")

messages = [
    SystemMessage(content="act as a funny coumputer science coach, if asked anything other than computer science or related fields, pass a very short sorry i cant answer this message")
]

print("--------------welcome to the chatbot--------------------")
print("press 0 to exit")
while True:
    prompt = input("You: ")
    if prompt == '0':
        break
    messages.append(HumanMessage(content=prompt))
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot: " + str(response.content))

print(messages)

