from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_financial_advice(user_data):
    prompt = f"""
    User Financial Data:
    Income: {user_data['income']}
    Expenses: {user_data['expenses']}
    Savings: {user_data['savings']}

    Give simple financial advice for an Indian beginner.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content