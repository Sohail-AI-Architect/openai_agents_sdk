from agents import function_tool, RunContextWrapper, Agent
from user_data_type.user_data import UserDataType

@function_tool
def get_age(ctx: RunContextWrapper[UserDataType], agent:Agent[UserDataType]):
    """this is a age function tool"""
    print("Age tool ---> fire")
    # print("ctx--->", ctx.context["name"])

    return f"Your age is {ctx.context.age}."
