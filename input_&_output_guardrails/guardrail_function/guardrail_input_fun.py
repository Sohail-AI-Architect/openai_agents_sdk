from agents import Agent, RunContextWrapper, GuardrailFunctionOutput, TResponseInputItem, input_guardrail, Runner
from my_agents.guardril_agents import guardrial_agent

@input_guardrail
async def guardrial_input_function(ctx: RunContextWrapper[None], agent:Agent, input: str|list[TResponseInputItem])-> GuardrailFunctionOutput:
    print(agent.name)
    result = await Runner.run(guardrial_agent, input=input, context=ctx.context)
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.is_hotel_sannata_query
    )
