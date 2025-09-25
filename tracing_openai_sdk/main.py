from agents import  RunConfig, Runner, set_tracing_export_api_key, enable_verbose_stdout_logging, trace
from my_agents.teacher_agent import assistant
from decouple import config

openai_key = config("OPENAI_API_KEY")

set_tracing_export_api_key(openai_key)
# enable_verbose_stdout_logging()

with trace("My Test WorkFlow"):

    res = Runner.run_sync(
    starting_agent=assistant,
    input="12+3=?",
   )
    
    result = Runner.run_sync(
    starting_agent=assistant,
    input=f"{res.final_output} * 1000",
    run_config=RunConfig(tracing_disabled=True) # tracing block True and Flase trancing unblock
   )

    print(result.final_output)  
