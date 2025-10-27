# modules/gemini_handler.py

import google.generativeai as genai
from config import GEMINI_API_KEY

# Configure Gemini API key
genai.configure(api_key=GEMINI_API_KEY)

def ask_gemini(question, context):
    """
    Sends context + question to Gemini API and returns the answer.
    
    Parameters:
        question (str): The user question to ask.
        context (str): Transcript or text to provide as context.

    Returns:
        str: Gemini's answer as text.
    """
    prompt = f"Use the following lecture content to answer the question:\n{context}\n\nQuestion: {question}\nAnswer:"
    
    response = genai.responses.create(
        model="gemini-1.5-t",
        prompt=prompt,
        temperature=0.2,
        max_output_tokens=500
    )
    
    return response.output_text
