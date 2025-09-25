from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_tool.tool import get_age
from instruction.dynamic_instruction import dynamic_instruction
from user_data_type.user_data import UserDataType

assistant = Agent[UserDataType](
    name="Assistant",
    instructions=dynamic_instruction,
    model=GEMINI_MODEL, 
    tools=[get_age],    
)


