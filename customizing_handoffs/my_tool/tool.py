from agents import function_tool


@function_tool
def plus(n1: int, n2: int):
    """this is a plus function tool"""
   
    print("plus tool--->fire ")
    return f"Your answer is {n1 + n2}."

@function_tool
def weather(city: str):
    """this is a weather function tool"""
    print("weather tool--->fire ")
    return f"The weather in {city} is sunny."
