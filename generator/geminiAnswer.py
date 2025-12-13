import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def safeGenerate(prompt, fallbackText):
    try:
        response =  model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.9, 
            "max_output_tokens": 800
        }
        )
        return response.candidates[0].content.parts[0].text.strip()+'...' if response and response.text else fallbackText
    except Exception as e:
        errorMsg = str(e).lower()
        if "quota" in errorMsg or "429" in errorMsg:
            return fallbackText
        raise e

   

def generateFromContext(question, contextText):
    prompt = f"""
    You are a helpful technical assistant.

    Answer ONLY using the provided context.
    If the context does not contain the answer, say: CONTEXT_NOT_FOUND.


    Context:
    {contextText}

    Question:
    {question}

    Answer:
    """

    return safeGenerate(prompt, "CONTEXT_NOT_FOUND")

def generateFromInternet(question):
    prompt = f"""
    You are a knowledgeable assistant.

    Answer the question clearly and concisely using your general knowledge.
    Do not mention sources.
    Do not mention documents or context.

    Question:
    {question}

    Answer:
    """
    return safeGenerate(
        prompt,
        "The information is not available at the moment. Please try again later."
    )
