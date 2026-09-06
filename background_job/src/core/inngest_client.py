import logging
import inngest
from dotenv import load_dotenv

load_dotenv()

#Create inngest client
inngest_client = inngest.Inngest(
    app_id="report-api",
    logger=logging.getLogger("uvicorn")
)

def get_inngest():

    return inngest_client

