import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Initialize model
api_key = os.getenv("GOOGLE_API_KEY")
model = ChatGoogleGenerativeAI(model="gemini-2.0-flash-lite", temperature=0.3, google_api_key=api_key)

def generate_answer(question: str, context_chunks: list) -> str:
    context_text = "\n\n".join(context_chunks)
    prompt_text = f"""
    Answer the banking question based ONLY on the provided context. 
    If the answer is not in the context, say "I'm sorry, I don't have information on that."

    Context: {context_text}

    Question: {question}

    Answer:"""

    # Use .invoke() to avoid "Object not callable" error
    response = model.invoke(prompt_text)
    return response.content
