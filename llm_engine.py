from openai import OpenAI
from config import OPENROUTER_API_KEY, MODEL
import time

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

def call_llm(prompt):

    for attempt in range(3):   # retry mechanism
        try:

            completion = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert professor generating MCQ questions."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=600,
                temperature=0.7,
                extra_headers={
                    "HTTP-Referer": "http://localhost",
                    "X-Title": "AI Quiz Generator"
                }
            )

            reply = completion.choices[0].message.content

            print("\nOPENROUTER RESPONSE:\n", reply)

            return reply

        except Exception as e:

            print("OpenRouter Error:", e)

            time.sleep(2)

    raise Exception("LLM failed after multiple retries")