from agents import InputGuardrailTripwireTriggered,OutputGuardrailTripwireTriggered, Runner, set_tracing_disabled
from my_agents.teacher_agent import hotel_assistant
from my_agents.guardril_agents import guardrial_agent

set_tracing_disabled(True)

try:

    result = Runner.run_sync(
    starting_agent=hotel_assistant,
    input="How many rooms in Hotel Sannata?",
   )

    print(result.final_output)
except InputGuardrailTripwireTriggered as e:
    print(f"Trip input \n {e}")

except OutputGuardrailTripwireTriggered as e:
    print(f"Trip output \n {e}")        