from openai import OpenAI
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Get API key from .env
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

with open("prompt.txt", "r") as f:
    system_prompt = f.read()

resume_text = input("Paste resume text: ")
job_description = input("Paste job description: ")

prompt = f"""
{system_prompt}

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}
"""

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": prompt}
    ],
    temperature=0.3
)

print("\n--- AI Suggestions ---\n")
print(response.choices[0].message.content)
