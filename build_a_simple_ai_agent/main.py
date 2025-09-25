from agents import  Runner, set_default_openai_api, set_default_openai_client, set_tracing_disabled
from my_agents.teacher_agent import gemini_agent
from my_agents.teacher_agent import groq_agent
from my_config.groq_config import GROQ_MODEL, groq_client
from my_config.gemini_config import GEMINI_MODEL, gemini_client
import rich

set_tracing_disabled(disabled=True)
set_default_openai_api("chat_completions")
set_default_openai_client(groq_client)

results = Runner.run_sync(
    starting_agent=groq_agent,
    input="who are you model name llm?",
)

rich.print(results.final_output)


# results = Runner.run_sync(
#     starting_agent=gemini_agent,
#     input="What is the capital of France?",
# )