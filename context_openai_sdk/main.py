from agents import  Runner, set_tracing_disabled 
from my_agents.teacher_agent import assistant
import rich
from user_data_type.user_data import UserDataType


set_tracing_disabled(disabled=True)

user_1 = UserDataType(name="Shoaib lal", age=50, role="Student")


results = Runner.run_sync(
    starting_agent=assistant,
    input="what is user age?",
    # context={"name": "nawaz lal", "age": 30,"role": "teacher"}
    context=user_1
)

rich.print(results.final_output)
