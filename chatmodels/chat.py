from dotenv import load_dotenv

load_dotenv()

import os
from langchain.chat_models import init_chat_model


geminiModel = init_chat_model("google_genai:gemini-3.5-flash-lite")
mistralModel = init_chat_model("mistral-small-2603")

response = geminiModel.invoke('what is machine learning')
mistralResponse = mistralModel.invoke('what is artificial intelligence?')
print(mistralResponse.content)

