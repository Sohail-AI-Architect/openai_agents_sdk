from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_hooks.my_agent_hooks import MyAgentHooks
from my_hooks.my_run_agent_hook import MyRunHooks  
from my_tools.tool import plus

math_assistant = Agent(
    name="Math Teacher",
    instructions="You are a helpful math teacher.",
    model=GEMINI_MODEL, 
    handoff_description="this is a good math teacher", 
    tools=[plus]  
)

assistant = Agent(
    name="Assistant",
    instructions="You are a helpful assistant.",
    model=GEMINI_MODEL, 
    hooks=MyAgentHooks(), 
    handoffs=[math_assistant]   
)


