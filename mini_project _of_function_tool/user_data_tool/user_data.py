import requests
import rich
from agents import function_tool

@function_tool
def fetch_user_data()-> list:
    """Fetch function for user data and return list"""
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    print("call---->fetch_user_data")
    return response.json()


@function_tool
def fetch_user_data_by_id(id:int)-> list:
    """fetch function for user data list"""
    url = f"https://jsonplaceholder.typicode.com/users/{id}"
    response = requests.get(url)
    print("call---->fetch_user_data_by_id")
    return response.json()
