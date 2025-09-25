from agents import function_tool


@function_tool
def plus(n1: int, n2: int) -> str:
    """
    This is plus function tool.

    Args:
        n1 (int): First number.
        n2 (int): Second number.

    Returns:
        str: The sum of n1 and n2 as a string.
    """
    print("plus ---> tool call")
    return f"Your answer is {n1 + n2}."