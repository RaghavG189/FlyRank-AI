from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from src.core.inngest_client import get_inngest
from src.core.report_store import get_report
import inngest

router = APIRouter(tags=['meta'])

inngest_client = get_inngest()

reports = get_report()
id = 0 #Id for the reports



#Endpoint that returns server health
@router.get("/health")
def health():

    return {"status": "ok"}



class ReportInput(BaseModel): #User input schema for reports

    topic: str

#Endpoint that calls make_report function
@router.post("/reports", status_code=202)
async def report(reportinput: ReportInput):

    if reportinput.topic.strip() == None:

        raise HTTPException(status_code=400, detail="Need to a value for topic.")

    global id
    id += 1

    report = {
        "id": id,
        "topic": reportinput.topic,
        "status": "pending"
    }

    reports[report.get("id")] = report

    await inngest_client.send(inngest.Event(name="report/requested", data=report)) 

    return report


@router.get("/reports/{report_id}")
def get_report_id(report_id:int):

    try:

        return reports[report_id]

    except KeyError as e:   

        raise HTTPException(status_code=404, detail="Report not found")


