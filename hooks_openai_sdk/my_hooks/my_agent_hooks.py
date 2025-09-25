from typing import Any
from agents import Agent, AgentHooks, RunContextWrapper, Tool
import requests

class MyAgentHooks(AgentHooks):
    async def on_start(self, context: RunContextWrapper, agent: Agent) -> None:
        """Called before the agent is invoked. Called each time the running agent is changed to this
        agent."""
        print("on_start--->fire")
        print("start agent:", agent.name)
        print("start context:", context.context)
        # url = f'https://jsonplaceholder.typicode.com/users/{context.context["id"]}'
        # res = requests.get(url)
        # result = res.json()
        # context.context["obj"] = result

    async def on_end(
        self,
        context: RunContextWrapper,
        agent: Agent,
        output: Any,
    ) -> None:
        """Called when the agent produces a final output."""
        print("on_end--->fire")
        print("end agent:", agent.name)
        print("end context:", context.context)
