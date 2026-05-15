from groq import Groq

client = Groq(
    api_key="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"
)

def ask_career_question(question):

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response.choices[0].message.content