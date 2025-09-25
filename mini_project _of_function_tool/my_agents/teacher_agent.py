from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_config.groq_config import GROQ_MODEL
from user_data_tool.user_data import fetch_user_data, fetch_user_data_by_id


gemini_agent = Agent(
    name="GEMINI AGENT",
    instructions="you are a helpful assistant.",
    model=GEMINI_MODEL
)


groq_agent = Agent(
    name="GROQ AGENT",
    instructions="you are a helpful assistant.",
    model=GROQ_MODEL,
    tools=[fetch_user_data, fetch_user_data_by_id]
)