from agents import function_tool, RunContextWrapper
from user_data_type.user_data import UserDataType

@function_tool
def get_age(ctx: RunContextWrapper[UserDataType]):
    """this is a function tool"""
   
    print("Age tool--->fire ")
    # print("Ctx--->",ctx.context["name"])
    # return f"Your age is {ctx.context['age']}."
    return f"Your age is {ctx.context.age}."                              
