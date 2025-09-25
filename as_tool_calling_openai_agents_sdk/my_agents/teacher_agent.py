from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_config.groq_config import GROQ_MODEL
from my_tool.tool import get_age, minus, multiply, plus, weather


gemini_agent = Agent(
    name="Sohail lal",
    instructions="you are a helpful assistant",
    model=GEMINI_MODEL,
)


groq_agent = Agent(
    name="Sohail lal",
    instructions="you are a helpful math teacher.",
    model=GROQ_MODEL,
    tools=[plus, minus, multiply],
)


agent = Agent(
    name="zohaib lal",
    instructions="you are a helpful assistant.",
    model=GROQ_MODEL,
    tools=[groq_agent.as_tool(tool_name="math_teacher",tool_description="This is a math teacher tool."),]
)

# print(agent.tools)
