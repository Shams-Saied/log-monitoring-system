from fastapi import FastAPI
from app.routes import logs, alerts
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Enterprise Log Monitoring System")

app.include_router(logs.router, prefix="/logs", tags=["Logs"])
app.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])

@app.get("/")
def root():
    return {"message": "API is running"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)