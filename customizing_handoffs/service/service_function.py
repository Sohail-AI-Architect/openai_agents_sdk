from agents import RunContextWrapper
from input_data_schema.input_data import MyInputData

async def service_function(ctx: RunContextWrapper, input_data: MyInputData):
    print(ctx.context)
    print(input_data.reason)
    # print(input_data.result)
    # print(input_data.advise)