from agents import RunContextWrapper
from user_data_type.user_data import UserDataType

def dynamic_instruction(ctx: RunContextWrapper[UserDataType], agent):
    return f"User name is {ctx.context.name}, you are a helpful assistant."