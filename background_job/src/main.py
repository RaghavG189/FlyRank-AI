#imports libraries used for fastapi
from fastapi import FastAPI
from src.routes.routes import router as routes
from contextlib import asynccontextmanager
from src.core.inngest_client import get_inngest
from src.functions.inngest_functions import say_hello, make_report, log_reports
import inngest.fast_api



#Decides what to do on start and close
@asynccontextmanager
async def lifespan(app:FastAPI):
    
    yield



#Creates app object
app = FastAPI(lifespan=lifespan)


#serve the endpoint 
inngest_client = get_inngest()

inngest.fast_api.serve(app, inngest_client, [say_hello, make_report, log_reports], serve_path="/api/inngest")


#Links router object from different .py files to app object
app.include_router(routes)
