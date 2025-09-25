from agents import Agent,handoff
from input_data_schema.input_data import MyInputData
from my_config.gemini_config import GEMINI_MODEL
from my_tool.tool import plus, weather
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from service.service_function import service_function
from agents.extensions import handoff_filters
from policy.active import policy_active

math_assistant = Agent(
    name="Math Assistant",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX} You are a helpful math assistant.""",
    model=GEMINI_MODEL, 
    tools=[plus], 
    handoff_description="This is a helpful math assistant."  
)

math_teacher = handoff(
    agent=math_assistant,
    tool_name_override="math_teacher",
    tool_description_override="This is a helpful math teacher.",
    on_handoff=service_function,
    input_type=MyInputData,
    input_filter=handoff_filters.remove_all_tools,
    is_enabled=policy_active
)

assistant = Agent(
    name="Assistant",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX} You are a helpful assistant.""",
    model=GEMINI_MODEL,  
    handoffs=[math_teacher],
    tools=[weather]
)

# print(assistant.handoffs)

