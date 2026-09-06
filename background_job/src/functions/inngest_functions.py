#import libraries
import inngest
from fastapi import APIRouter
from src.core.inngest_client import get_inngest
import datetime


inngest_client = get_inngest()


@inngest_client.create_function(fn_id="say_hello", trigger=inngest.TriggerEvent(event="test/hello"),)
async def say_hello(ctx: inngest.Context) -> str:
    ctx.logger.info(ctx.event)

    await ctx.step.sleep(step_id= "pause 5 seconds", duration=datetime.timedelta(seconds=5))

    return "Hello from the background!"