from openai import OpenAI

from app.config import OPENAI_API_KEY

client = OpenAI(
    api_key=OPENAI_API_KEY
)


def chat_with_ai(prompt: str):

    try:

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"OpenAI Error: {str(e)}"