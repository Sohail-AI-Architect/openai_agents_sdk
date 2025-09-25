from agents import GuardrailFunctionOutput, output_guardrail, RunContextWrapper, Runner
from my_agents.guardril_agents import guardrial_agent

@output_guardrail
async def guardrail_output_function(ctx:RunContextWrapper,agent,output):
    result = await Runner.run(guardrial_agent,input=output,context=ctx.context)
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.is_hotel_sannata_account_or_tax_query
    )
