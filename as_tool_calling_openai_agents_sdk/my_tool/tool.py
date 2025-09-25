from agents import function_tool

@function_tool
def plus(a:int, b:int)->int: 
    """this is a function tool 
    arg:
    a: int
    b: int
    return:int
    """
    print("plus function tool --->fire ")                                 
    return a + b

@function_tool                                                                                                                                                                                                                                                                                  
async def minus(a:int, b:int)->int: 
    """this is a function tool 
    arg:
    a: int
    b: int
    return:int
    """
    print("minus function tool --->fire ")
    return a - b

@function_tool
async def multiply(a:int, b:int)->int: 
    """this is a function tool 
    arg:
    a: int
    b: int
    return:int
    """
    print("multiply function tool --->fire ")
    return a * b


@function_tool
def weather(city: str) -> str:
    """
    This is weather function tool.

    Args:
        city (str): The name of the city.

    Returns:
        str: The weather information for the city.
    """
    print("weather ---> tool call")
    return f"The weather in {city} is sunny with a temperature of 25°C."

@function_tool
def get_age(ctx):
    """This is a function to get age"""
    print("Age tool--->fire")
    return f"Your age is 40."
