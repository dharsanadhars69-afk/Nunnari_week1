import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # reads the .env file
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

question = input("Ask something: ")

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    response_format={"type": "json_object"},
    messages=[
        {"role": "system",
         "content": "Reply only in JSON with fields: "
                    "answer (string), difficulty (easy/medium/hard), "
                    "keywords (list of strings)."},
        {"role": "user", "content": question},
    ],
)

data = json.loads(response.choices[0].message.content)
print(json.dumps(data, indent=2))