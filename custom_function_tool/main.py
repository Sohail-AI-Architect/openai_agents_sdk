from agents import  Runner, set_tracing_disabled 
from my_agents.teacher_agent import assistant
import rich



set_tracing_disabled(disabled=True)



results = Runner.run_sync(
    starting_agent=assistant,
    input="2+8=?",
    # context={"name": "nawaz lal", "age": 30,"role": "teacher"}
    # context=
)

rich.print(results.final_output)
