from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from data_schema.my_data_output import MyDataOutput

guardrial_agent = Agent(
    name="Guardrial Agent",
    instructions="Check Hotel Sannata's quries and account or tax query.",
    model=GEMINI_MODEL,
    output_type=MyDataOutput
)