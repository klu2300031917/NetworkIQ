import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_recommendation(product, region, demand, stock):

    prompt = f"""
You are an Inventory Optimization AI.

Product: {product}
Region: {region}
Demand: {demand}
Current Stock: {stock}

Give:
1. Short recommendation
2. Business reason
3. Priority (High/Medium/Low)

Keep it under 80 words.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text