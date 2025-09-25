from decouple import config
from agents import AsyncOpenAI,OpenAIChatCompletionsModel


key=config('GROQ_API_KEY')
base_url=config('GROQ_BASE_URL')

groq_client =AsyncOpenAI(
    api_key=key,
    base_url=base_url
)

GROQ_MODEL = OpenAIChatCompletionsModel(
    model="llama-3.3-70b-versatile",
    openai_client=groq_client
)