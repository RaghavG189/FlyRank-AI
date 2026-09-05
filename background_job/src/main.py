#imports libraries used for fastapi
from fastapi import FastAPI
from src.routes.meta_routes import router as metaroutes


#Creates app object
app = FastAPI()





#Links router object from different .py files to app object
app.include_router(metaroutes)