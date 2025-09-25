from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_config.groq_config import GROQ_MODEL
from my_data.data import MyDataClass



gemini_agent = Agent(
    name="GEMINI AGENT",
    instructions="you are a helpful assistant.",
    model=GEMINI_MODEL,
    output_type=MyDataClass

)


groq_agent = Agent(
    name="GROQ AGENT",
    instructions="you are a helpful assistant.",
    model=GROQ_MODEL

)