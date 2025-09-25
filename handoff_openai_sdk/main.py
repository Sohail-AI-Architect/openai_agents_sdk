from agents import  Runner, set_tracing_disabled 
from my_agents.teacher_agent import assistant
from user_data_type.user_data import UserDataType
import rich


set_tracing_disabled(disabled=True)

user_1 = UserDataType(name="Gulzari lal", age=50, role="Student")

results = Runner.run_sync(
    starting_agent=assistant,
    input="What is age of user?",
    # context={"name":"Ali lal","age":30,"role":"teacher"},
    context=user_1,
)

rich.print(results.final_output)
