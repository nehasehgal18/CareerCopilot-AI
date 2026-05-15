from groq import Groq

client = Groq(
    api_key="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"
)

def generate_resume_suggestions(resume, jd):

    prompt = f"""
    Resume:
    {resume}

    Job Description:
    {jd}

    Suggest:
    1. ATS improvements
    2. Missing skills
    3. Better resume bullet points
    4. Resume optimization suggestions
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content