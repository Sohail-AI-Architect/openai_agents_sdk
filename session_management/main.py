import asyncio
from agents import Runner, set_tracing_disabled, SQLiteSession
from my_agents.teacher_agent import assistant
from storage import database_path


async def main():
    set_tracing_disabled(disabled=True)
    session = SQLiteSession("user_2", str(database_path()))
    while True:
        prompt = input("Write prompt here: ")
        if prompt == "exit":
            break
        result = await Runner.run(starting_agent=assistant, input=prompt, session=session)
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
