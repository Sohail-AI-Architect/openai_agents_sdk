from agents import  Runner, set_tracing_disabled, SQLiteSession
from my_agents.teacher_agent import assistant
from rich import print
import asyncio

set_tracing_disabled(disabled=True)

session = SQLiteSession("user_2","conversation.db")

async def main():
   await session.clear_session()
   user_data = await session.get_items()
   for user in user_data:
       print(f"{user['role']}: {user['content']}")

   while True:

       prompt = input("Write prompt here: ")

       if prompt == "exit":
           break

       results = await Runner.run(
       starting_agent=assistant,
       input=prompt,
       session=session,
   )
  
   print(results.final_output)