#import libraries
import inngest
from fastapi import APIRouter
from src.core.inngest_client import get_inngest
from src.core.report_store import get_report
import datetime
import json


inngest_client = get_inngest()

reports = get_report()


@inngest_client.create_function(fn_id="say_hello", trigger=inngest.TriggerEvent(event="test/hello"),)
async def say_hello(ctx: inngest.Context) -> str:
    ctx.logger.info(ctx.event)

    await ctx.step.sleep(step_id= "pause 5 seconds", duration=datetime.timedelta(seconds=5))

    return "Hello from the background!"


#Create function to handle failed report
async def failed_report(ctx: inngest.Context):

    data = dict(ctx.event.data)

    id = data['event']['data']['id']
    report = reports[id]

    report['status'] = 'failed'
    

@inngest_client.create_function(fn_id="make_report", trigger=inngest.TriggerEvent(event="report/requested"), retries=2, on_failure=failed_report)
async def make_report(ctx: inngest.Context):

    def update_report(ctx: inngest.Context, reports: dict):

        data = dict(ctx.event.data)

        #Cause a retry if topic is fail
        if data['topic'].strip().lower() == "fail":
            raise RuntimeError("The report oven is broken!")


        id = data["id"]
        report = reports[id]

        report['status'] = 'done'


    await ctx.step.sleep(step_id="do-the-slow- work", duration=datetime.timedelta(seconds=8))
    await ctx.step.run("build-report", update_report, ctx, reports)


#Uses cron to run periodically - every minute
@inngest_client.create_function(fn_id="heartbeat", trigger=inngest.TriggerCron(cron="* * * * *"),)
async def log_reports(ctx: inngest.Context):

    pending = sum(1 for report in reports.values() if report['status'] == 'pending') 
    done = sum(1 for report in reports.values() if report['status'] == 'done') 
    failed = sum(1 for report in reports.values() if report['status'] == 'failed') 

    ctx.logger.info(f"Pending: {pending}, Done: {done}, Failed: {failed}")

    return f"Pending: {pending}, Done: {done}, Failed: {failed}"