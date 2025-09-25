from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_tool.tool import plus

assistant = Agent(
    name="Assistant",
    instructions="You are a helpful assistant.",
    model=GEMINI_MODEL, 
    tools=[plus],    
)


