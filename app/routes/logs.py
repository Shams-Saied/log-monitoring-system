from fastapi import APIRouter
from app.models import LogCreate, LogResponse
from app.crud import insert_log, fetch_logs

router = APIRouter()

@router.post("/", response_model=dict)
def create_log(log: LogCreate):
    log_id = insert_log(log)
    return {"status": "success", "log_id": log_id}


@router.get("/", response_model=list[LogResponse])
def get_logs():
    return fetch_logs()