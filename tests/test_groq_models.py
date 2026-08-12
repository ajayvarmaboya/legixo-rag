from openai import OpenAI

from app.config import GROQ_API_KEY


client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
)


models = client.models.list()

for model in models.data:
    print(model.id)