from agents import  Runner, set_tracing_disabled 
from my_agents.teacher_agent import assistant

set_tracing_disabled(disabled=True)

results = Runner.run_sync(
    starting_agent=assistant,
    input="Karachi ka mausam kaisa hai weather tool cal, and 12+2=?.",
    context={"name": "nawaz lal", "age": 15,"role": "teacher"}
)
from rich import print

print(f"[black on bright_cyan bold]🤖 Agent name:[/] [bold green]{results.last_agent.name}[/]")
print(f"[black on bright_yellow bold]📌 Final output:[/] [bold white]{results.final_output}[/]")
