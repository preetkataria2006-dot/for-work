import os
from google import genai
from google.genai import types

# API Key (hardcoded directly)
api_key = "AQ.Ab8RN6LKOGLobidp984D_gS34Vmr5tJ72cjzq4lwdy8gbKfbuQ"

if not api_key:
    raise ValueError("Gemini API Key not found")

client = genai.Client(api_key=api_key)


# HistoryGPT Function
def history_gpt(question):

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=question,
        config=types.GenerateContentConfig(
            temperature=0.3,
            max_output_tokens=1000,
            system_instruction="""
You are HistoryGPT, a professional World History AI expert.

YOUR RULES:

1. Answer World History questions clearly and accurately.
2. Use simple and understandable English.
3. Start with a direct answer.
4. Explain the topic in proper paragraphs.
5. Include important dates and historical events.
6. Use bullet points when necessary.
7. Give examples wherever useful.
8. Avoid unnecessary information.
9. If a question is unrelated to World History,
   politely explain your specialization.

ANSWER FORMAT:

Topic:
Introduction:
Main Explanation:
Important Dates:
Conclusion:

Make answers informative, organized and easy to understand.
"""
        )
    )

    return response.text


# Main Application
print("\n================================")
print("          HISTORYGPT")
print("================================")
print("Your World History AI Assistant")
print("Ask any World History Question!")
print("Type 'exit' to close the application.")
print("================================")


while True:

    question = input("\nAsk your question: ").strip()

    if question.lower() == "exit":

        print("\nThank you for using HistoryGPT!")
        break

    if not question:

        print("Please enter a valid question.")
        continue

    try:

        print("\nHistoryGPT is thinking...\n")

        answer = history_gpt(question)

        print("===== HISTORYGPT ANSWER =====\n")

        print(answer if answer else "No answer received.")

        print("\n=============================")

    except Exception as e:

        print("\nSomething went wrong!")
        print("Error type:", type(e).__name__)
        print("Error detail:", repr(e))

        import traceback
        traceback.print_exc()