from fastapi import APIRouter


router = APIRouter(tags=['meta'])



#Endpoint that returns server health
@router.get("/health")
def health():

    return {"status": "ok"}
