import tomllib
from pathlib import Path
from groq import Groq

try:
    with open(".streamlit/secrets.toml", "rb") as file:
        secrets = tomllib.load(file)

    api_key = secrets.get("GROQ_API_KEY")

    if not api_key or api_key == "YOUR_NEW_API_KEY":
        raise ValueError("Add your new Groq API key to secrets.toml")

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": "Reply: Groq connection successful"}],
        max_completion_tokens=100
    )

    print("SUCCESS: Groq API connected!")
    print(response.choices[0].message.content)

except Exception as error:
    print("CONNECTION FAILED:", error)
