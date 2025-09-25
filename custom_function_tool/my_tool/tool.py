from agents import function_tool, FunctionTool


subtract = FunctionTool(
    name="subtract function",
)

@function_tool
def plus(n1: int, n2: int):
    """this is a function tool"""
   
    print("plus tool--->fire ")
    return f"Your answer is {n1 + n2}."
