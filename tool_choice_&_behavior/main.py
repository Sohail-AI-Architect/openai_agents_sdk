from agents import  Runner, set_tracing_disabled 
from my_agents.teacher_agent import gemini_agent
import rich


set_tracing_disabled(disabled=True)

results = Runner.run_sync(
    starting_agent=gemini_agent,
    input="10+5=?",
    # max_turns=4
)

rich.print(results.final_output)
