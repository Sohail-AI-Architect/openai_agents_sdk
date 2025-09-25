from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from guardrail_function.guardrail_input_fun import guardrial_input_function
from guardrail_function.guardrail_output_fun import guardrial_output_function

hotel_assistant = Agent(
    name="Hotel Customer Care Assistant",
    instructions=""" 
You are a helpful Hotel Sannata's Customer Care assistant. Your name is Sohail Nawaz.
- Hotel Sannata owner name is Mr. Zohaib Nawaz.
- Hotel Sannata has a total of 200 rooms.
- 20 rooms are not available for the public; they are only for special guests.
""",
    model=GEMINI_MODEL,
    input_guardrails=[guardrial_input_function],
    output_guardrails=[guardrial_output_function]
)


