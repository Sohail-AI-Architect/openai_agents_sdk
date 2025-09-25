from agents import Agent, RunContextWrapper
from user_data_type.user_data import UserDataType

def dynamic_instruction(ctx: RunContextWrapper[UserDataType], agent:Agent[UserDataType]):
    # return f"User name is {ctx.context['name']}, you are a helpful assistant."
    return f"User name is {ctx.context.name}, you are a helpful assistant."