from agents import  Runner, set_default_openai_api, set_default_openai_client, set_tracing_disabled, enable_verbose_stdout_logging
from my_agents.teacher_agent import gemini_agent
from my_agents.teacher_agent import groq_agent
from my_config.groq_config import GROQ_MODEL, groq_client
from my_config.gemini_config import GEMINI_MODEL, gemini_client
import rich


set_tracing_disabled(disabled=True)
# enable_verbose_stdout_logging()
set_default_openai_api("chat_completions")
set_default_openai_client(groq_client)

results = Runner.run_sync(
    starting_agent=groq_agent,
    input="mujhe user ka data chahiye jis id 3 ho",
)

rich.print(results.final_output)
