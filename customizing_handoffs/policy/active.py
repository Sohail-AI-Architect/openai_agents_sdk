from agents import RunContextWrapper, Agent

async def policy_active(ctx: RunContextWrapper, agent: Agent):
    if ctx.context.get("age", 0) >= 18:
        return True
    return False
