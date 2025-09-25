from agents import Agent, ModelSettings, StopAtTools
from my_config.gemini_config import GEMINI_MODEL
from my_tool.tool import plus, minus, multiply  



gemini_agent = Agent(
    name="Sohail lal",
    instructions="you are a helpful math teacher.",
    model=GEMINI_MODEL,
    tools=[plus, minus, multiply],
    tool_use_behavior=StopAtTools(stop_at_tool_names=["plus", "multiply"]),
    model_settings=ModelSettings(tool_choice="minus",parallel_tool_calls=False),
    reset_tool_choice=True,
)


