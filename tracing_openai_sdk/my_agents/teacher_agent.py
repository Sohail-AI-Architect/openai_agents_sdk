from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_tool.tool import plus

# math_assistant = Agent(
#     name="My Math Teacher",
#     instructions="You are a helpful Math Teacher.",
#     model=GEMINI_MODEL,  
#     tools=[plus],
#     handoff_description="This is math Teacher."
# )

assistant = Agent(
    name="My Math Teacher",
    instructions="You are a helpful assistant.",
    model=GEMINI_MODEL,  
    # handoffs=[math_assistant]
    
)


