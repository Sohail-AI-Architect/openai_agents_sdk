from typing import Any
from agents import RunContextWrapper, RunHooks, Agent, Tool


class MyRunHooks(RunHooks):
    async def on_agent_start(self, context: RunContextWrapper, agent: Agent) -> None:
        """Called before the agent is invoked. Called each time the current agent changes."""
        print("start run hooks--->fire")
        print("Agent name:", agent.name)

    async def on_agent_end(
        self,
        context: RunContextWrapper,
        agent: Agent,
        output: Any,
    ) -> None:
        """Called when the agent produces a final output."""
        print("end run hooks--->fire")
        print("Agent name:", agent.name)

    async def on_handoff(
        self,
        context: RunContextWrapper,
        from_agent: Agent,
        to_agent: Agent,
    ) -> None:
        """Called when a handoff occurs."""
        print("handoff run hooks--->fire")
        print("From Agent name:", from_agent.name)
        print("To Agent name:", to_agent.name)

    async def on_tool_start(
        self,
        context: RunContextWrapper,
        agent: Agent,
        tool: Tool,
    ) -> None:
        """Called concurrently with tool invocation."""
        print("on_tool_start--->fire")
        # print("tool parameter:", tool)

    async def on_tool_end(
        self,
        context: RunContextWrapper,
        agent: Agent,
        tool: Tool,
        result: str,
    ) -> None:
        """Called after a tool is invoked."""
        print("on_tool_end--->fire")