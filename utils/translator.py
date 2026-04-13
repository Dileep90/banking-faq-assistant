import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
model = ChatGoogleGenerativeAI(model="gemini-2.0-flash-lite", temperature=0.4, google_api_key=api_key)

def translate_answer(answer: str, target_language: str) -> str:
    if target_language.lower() == "english":
        return answer

    query = f"Translate the following banking answer into {target_language}. Keep it professional: {answer}"

    # Use .invoke() to avoid "Object not callable" error
    response = model.invoke(query)
    return response.content
