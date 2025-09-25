from agents import function_tool

@function_tool
def plus(n1: int, n2: int):
    """Plus function tool"""
    print("plus tool fire--->")
    return f"You answer is {n1+n2}"

