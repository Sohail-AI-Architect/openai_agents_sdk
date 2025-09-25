from agents import  ItemHelpers, Runner, set_tracing_disabled 
from my_agents.teacher_agent import assistant
import rich
import asyncio

set_tracing_disabled(disabled=True)

#--------run_sync--------

# results = Runner.run_sync(
#     starting_agent=assistant,
#     input="2+8=?",
# )

# rich.print(results.final_output)

#--------run---------
# async def main():
#     result = await Runner.run(
#     starting_agent=assistant,
#     input="hello",

# )
#     print(result.final_output)

# asyncio.run(main())    

from agents import Runner, set_tracing_disabled
from my_agents.teacher_agent import assistant
import asyncio

set_tracing_disabled(disabled=True)

# -------- run_streamed --------

async def main():
    result = Runner.run_streamed(
        starting_agent=assistant,
        input="2+5=?",
    )

    async for event in result.stream_events():
        if event.type == "run_item_stream_event":
            # Assistant message output (using ItemHelper)
            if event.item.type == "message_output_item":
                text = ItemHelpers.text_message_output(event.item)
                if text:
                    print(f"-- Message output: {text}")

            # Tool output
            elif event.item.type == "tool_call_output_item":
                print(f"-- Tool output: {event.item.output}")

    print("\nFinal Output:", result.final_output)


asyncio.run(main())

